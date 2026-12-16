import sys

if __name__ == "__main__" and "--reminder-service" in sys.argv:
    from reminders.scheduler import start_scheduler
    start_scheduler()
    sys.exit(0)

if __name__ == "__main__" and "--camera-mode" in sys.argv:
    import runpy

    camera_modules = {
        "camera_vision.py": "vision.camera_vision",
        "object_detection.py": "vision.object_detection",
        "camera_ocr.py": "vision.camera_ocr",
        "live_ai_vision.py": "vision.live_ai_vision",
        "combined_vision.py": "vision.combined_vision"
    }

    index = sys.argv.index("--camera-mode")

    if index + 1 >= len(sys.argv):
        sys.exit("Camera mode missing")

    module = camera_modules.get(sys.argv[index + 1])

    if module is None:
        sys.exit("Invalid camera mode")

    runpy.run_module(module, run_name="__main__")
    sys.exit(0)

import reminders.dashboard_service
import sys
from pathlib import Path
import time
import psutil

from core.ai_brain import ask_shiva
import core.ai_brain as brain
from voice.voice_assistant import listen, speak
from voice.dashboard_wake import wait_for_wake

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QHBoxLayout, QGridLayout,
    QLabel, QPushButton, QLineEdit,
    QTextEdit, QComboBox, QCheckBox, QInputDialog, QDialog, QMessageBox, QScrollArea
)

from PySide6.QtCore import (
    Qt, QTimer, QThread, Signal, QProcess
)

from PySide6.QtGui import QTextCursor


# Background AI and Voice Worker
class AIWorker(QThread):

    response_ready = Signal(str)
    user_text = Signal(str)
    status_changed = Signal(str)
    stop_requested = Signal()

    def __init__(
        self,
        question="",
        voice_mode=False,
        language="hi-IN",
        voice_enabled=True,
        wake_mode=False
    ):
        super().__init__()

        self.question = question
        self.voice_mode = voice_mode
        self.language = language
        self.voice_enabled = voice_enabled
        self.wake_mode = wake_mode

    def run(self):

        try:

            question = self.question

            if self.wake_mode:
                self.continuous_session()
                return

            if False:
                self.status_changed.emit("WAITING FOR HEY SHIVA")
                if not wait_for_wake(self.isInterruptionRequested):
                    return
                if self.isInterruptionRequested():
                    return
                if self.voice_enabled:
                    self.status_changed.emit("SPEAKING")
                    speak("Yes Sir. I am listening.")
                if self.isInterruptionRequested():
                    return

            if self.voice_mode or self.wake_mode:

                self.status_changed.emit("LISTENING")
                self.response_ready.emit("Listening... Speak your command now.")

                question = listen(self.language)

                if self.isInterruptionRequested():
                    return

                if not question:

                    self.response_ready.emit(
                        "No voice detected. Please try again."
                    )

                    return

                self.user_text.emit(question)

            if self.isInterruptionRequested():
                return

            if question.lower().strip(" .!?") in ("stop assistant", "stop shiva", "exit", "goodbye"):
                self.stop_requested.emit()
                self.response_ready.emit("Assistant stopped.")
                return

            self.status_changed.emit("THINKING")

            vision_command = question.lower().strip(" .!?") in (
                "read screen", "read my screen", "explain my screen", "read screen error",
                "what is on my screen", "analyze my screen"
            )
            if vision_command:
                self.status_changed.emit("SCREEN CAPTURE IN 5 SEC")
                for _ in range(50):
                    if self.isInterruptionRequested():
                        return
                    time.sleep(0.1)
            answer = ask_shiva(question)

            if self.isInterruptionRequested():
                return

            self.response_ready.emit(answer)

            if (
                self.voice_enabled
                and not vision_command
                and question.lower().strip(" .!?") not in ("show memory", "show chat history", "what is my name", "mera naam kya hai")
                and not question.lower().strip().startswith(("recall ", "remember ", "forget "))
                and not answer.startswith("Error:")
                and not self.isInterruptionRequested()
            ):

                self.status_changed.emit("SPEAKING")

                speak(answer)

        except Exception as e:

            if self.wake_mode:
                self.stop_requested.emit()
            self.response_ready.emit(
                f"Error: {e}"
            )


    def continuous_session(self):

        self.status_changed.emit("WAITING FOR HEY SHIVA")

        if not wait_for_wake(self.isInterruptionRequested):
            return

        if self.isInterruptionRequested():
            return

        if self.voice_enabled:
            speak("Yes Sir. I am listening.")

        while not self.isInterruptionRequested():

            question = listen(
                self.language,
                timeout=30,
                on_ready=lambda: (
                    self.status_changed.emit("LISTENING"),
                    self.response_ready.emit("Speak now.")
                )
            )

            if self.isInterruptionRequested():
                return

            if not question:
                self.response_ready.emit("Returning to standby.")
                return

            self.user_text.emit(question)

            command = " ".join(
                question.lower().strip(" .!?\u0964").split()
            )

            if command in (
                "stop listening",
                "top listening",
                "stop listening please",
                "top listening please",
                "standby mode",
                "stand by mode",
                "standby",
                "stand by",
                "go to sleep",
                "\u0938\u094d\u091f\u0949\u092a \u0932\u093f\u0938\u0928\u093f\u0902\u0917",
                "\u091f\u0949\u092a \u0932\u093f\u0938\u0928\u093f\u0902\u0917",
                "\u0938\u0941\u0928\u0928\u093e \u092c\u0902\u0926 \u0915\u0930\u094b",
                "\u0938\u0941\u0928\u093e \u092c\u0902\u0926 \u0915\u0930\u094b",
                "\u092c\u0938 \u0915\u0930\u094b",
                "\u0938\u094b \u091c\u093e\u0913"
            ):
                self.response_ready.emit("Standby mode.")
                return

            if command in (
                "stop assistant", "stop shiva",
                "\u0936\u093f\u0935\u093e \u092c\u0902\u0926 \u0939\u094b \u091c\u093e\u0913"
            ):
                self.stop_requested.emit()
                self.response_ready.emit("Assistant stopped.")
                return

            if command in (
                "hey shiva", "hey sheva",
                "\u0939\u0947 \u0936\u093f\u0935\u093e",
                "\u0939\u0947 \u0936\u093f\u0935"
            ):
                continue

            self.status_changed.emit("THINKING")

            answer = ask_shiva(question)

            if self.isInterruptionRequested():
                return

            self.response_ready.emit(answer)

            private = command.startswith(
                ("recall ", "remember ", "forget ")
            ) or command in (
                "show memory", "show chat history",
                "what is my name", "mera naam kya hai",
                "read screen", "read my screen", "explain my screen",
                "read screen error", "what is on my screen",
                "analyze my screen"
            )

            if self.voice_enabled and not private:
                self.status_changed.emit("SPEAKING")
                speak(answer)


# SHIVA AI Dashboard
class ShivaAI(QMainWindow):

    def __init__(self):

        super().__init__()

        self.camera_process = None
        self.worker = None
        self.closing = False
        self.wake_enabled = False

        self.setWindowTitle(
            "SHIVA AI - Personal Assistant"
        )

        self.resize(1100, 720)
        self.setMinimumSize(760, 520)

        self.setStyleSheet("""
            QMainWindow, QWidget {
                background-color: #050b16;
                color: #e2e8f0;
                font-family: Segoe UI;
                font-size: 14px;
            }

            QPushButton {
                background-color: #0c1c2e;
                color: #22d3ee;
                border: 1px solid #164e63;
                border-radius: 10px;
                padding: 8px;
                min-height: 22px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #164e63;
                border: 1px solid #22d3ee;
            }

            QPushButton:disabled {
                color: #64748b;
                background-color: #111827;
            }

            QLineEdit, QTextEdit, QComboBox {
                background-color: #0b192b;
                border: 1px solid #164e63;
                border-radius: 10px;
                padding: 12px;
                color: white;
            }

            QCheckBox {
                color: #67e8f9;
                font-weight: bold;
            }
        """)

        central = QWidget()
        self.setCentralWidget(central)
        outer = QHBoxLayout(central)
        outer.setContentsMargins(14, 14, 14, 14)
        outer.setSpacing(16)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFixedWidth(230)
        sidebar = QWidget()
        nav = QVBoxLayout(sidebar)
        nav.setSpacing(8)
        title = QLabel("SHIVA AI")
        title.setStyleSheet("font-size: 28px; font-weight: bold; color: #22d3ee;")
        nav.addWidget(title)
        nav.addWidget(QLabel("PERSONAL ASSISTANT"))
        self.core = QLabel("SHIVA\nAI CORE")
        self.core.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.core.setFixedSize(112, 112)
        self.core.setStyleSheet("background: #0c293c; border: 3px solid #22d3ee; border-radius: 56px; color: #67e8f9; font-size: 15px; font-weight: bold;")
        nav.addWidget(self.core, 0, Qt.AlignmentFlag.AlignHCenter)
        for name in ("AI Chat", "Voice Assistant", "AI Vision", "Camera Vision", "PC Control", "AI Memory", "Automation"):
            button = QPushButton(name)
            button.clicked.connect(lambda checked=False, n=name: self.open_module(n))
            nav.addWidget(button)
        nav.addStretch(1)
        scroll.setWidget(sidebar)
        outer.addWidget(scroll)
        layout = QVBoxLayout()
        layout.setSpacing(10)
        outer.addLayout(layout, 1)
        welcome = QLabel("WELCOME, SHAILESH")
        welcome.setStyleSheet("font-size: 22px; color: #67e8f9; font-weight: bold;")
        layout.addWidget(welcome)
        self.system_status = QLabel()
        self.system_status.setStyleSheet("color: #4ade80;")
        layout.addWidget(self.system_status)
        self.ai_status = QLabel("AI BRAIN: READY")
        self.ai_status.setStyleSheet("color: #22d3ee;")
        layout.addWidget(self.ai_status)
        engine_layout = QHBoxLayout()
        engine_layout.addWidget(QLabel("AI Engine:"))
        self.ai_mode = QComboBox()
        self.ai_mode.addItem("Local AI", "local")
        self.ai_mode.addItem("Auto AI", "auto")
        self.ai_mode.addItem("Cloud AI", "cloud")
        engine_layout.addWidget(self.ai_mode, 1)
        layout.addLayout(engine_layout)
        self.engine_info = QLabel()
        self.engine_info.setWordWrap(True)
        self.engine_info.setStyleSheet("color: #94a3b8; font-size: 12px;")
        layout.addWidget(self.engine_info)
        self.ai_mode.currentIndexChanged.connect(self.change_ai_mode)
        self.sync_ai_mode()
        voice_layout = QHBoxLayout()
        voice_layout.addWidget(QLabel("Microphone:"))
        self.language = QComboBox()
        self.language.addItem("Hindi", "hi-IN")
        self.language.addItem("English", "en-IN")
        voice_layout.addWidget(self.language)
        self.voice_toggle = QCheckBox("Voice Response ON")
        self.voice_toggle.setChecked(False)
        voice_layout.addWidget(self.voice_toggle)
        layout.addLayout(voice_layout)
        self.memory_toggle = QCheckBox("Automatic Memory OFF")
        self.memory_toggle.setChecked(brain.AUTO_MEMORY)
        self.memory_toggle.toggled.connect(self.toggle_memory)
        layout.addWidget(self.memory_toggle)
        self.sync_memory_toggle()
        wake_layout = QHBoxLayout()
        self.wake_button = QPushButton("Wake Word OFF - Click to enable")
        self.wake_button.clicked.connect(self.toggle_wake)
        self.stop_button = QPushButton("Stop Assistant")
        self.stop_button.clicked.connect(self.stop_assistant)
        wake_layout.addWidget(self.wake_button, 1)
        wake_layout.addWidget(self.stop_button)
        layout.addLayout(wake_layout)
        self.chat = QTextEdit()
        self.chat.setReadOnly(True)
        self.chat.setMinimumHeight(120)
        self.chat.setPlainText("SHIVA AI: Hello Shailesh!\nYour personal assistant is ready.")
        layout.addWidget(self.chat, 1)
        command_layout = QHBoxLayout()
        self.command = QLineEdit()
        self.command.setPlaceholderText("Ask SHIVA AI anything...")
        self.command.returnPressed.connect(self.send_command)
        self.mic_button = QPushButton("MIC")
        self.mic_button.clicked.connect(self.start_voice)
        self.send_button = QPushButton("SEND")
        self.send_button.clicked.connect(self.send_command)
        command_layout.addWidget(self.command, 1)
        command_layout.addWidget(self.mic_button)
        command_layout.addWidget(self.send_button)
        layout.addLayout(command_layout)
        footer = QLabel("SHIVA AI v1.0.1 | HYBRID AI DASHBOARD")
        footer.setStyleSheet("color: #22d3ee;")
        layout.addWidget(footer)

        # System Monitoring

        self.timer = QTimer(self)

        self.timer.timeout.connect(
            self.update_status
        )

        self.timer.start(1000)

        self.update_status()

    def sync_ai_mode(self):
        mode = brain.AI_MODE
        self.ai_mode.blockSignals(True)
        self.ai_mode.setCurrentIndex(self.ai_mode.findData(mode))
        self.ai_mode.blockSignals(False)
        if brain.AUTO_MEMORY:
            info = "Memory ON: local Qwen processing only."
        elif mode == "local":
            info = "Local Qwen | AI text stays on this PC. Voice services may use internet."
        else:
            info = "Gemini + Qwen fallback | General questions sent to Google. Avoid private data."
        self.engine_info.setText(info)

    def change_ai_mode(self, index):
        if self.worker is not None or self.camera_process is not None or self.closing:
            self.sync_ai_mode()
            return
        mode = self.ai_mode.itemData(index)
        if mode not in ("local", "auto", "cloud"):
            return
        if mode != "local" and brain.AI_MODE == "local":
            answer = QMessageBox.question(self, "Enable Cloud AI", "General questions will be sent to Google Gemini. Do not enter passwords or private data. Enable cloud AI?")
            if answer != QMessageBox.StandardButton.Yes:
                self.sync_ai_mode()
                return
        answer = ask_shiva(mode + " mode")
        self.sync_ai_mode()
        self.add_message("SHIVA AI: " + answer)

    def sync_memory_toggle(self):
        enabled = bool(brain.AUTO_MEMORY)
        self.memory_toggle.blockSignals(True)
        self.memory_toggle.setChecked(enabled)
        self.memory_toggle.setText("Automatic Memory " + ("ON" if enabled else "OFF"))
        self.memory_toggle.blockSignals(False)
        self.sync_ai_mode()

    def toggle_memory(self, enabled):
        if self.worker is not None or self.camera_process is not None or self.closing:
            self.sync_memory_toggle()
            return
        answer = ask_shiva("memory on" if enabled else "memory off")
        self.sync_memory_toggle()
        self.add_message("SHIVA AI: " + answer)

    def update_status(self):

        cpu = psutil.cpu_percent()
        ram = psutil.virtual_memory().percent

        self.system_status.setText(
            f"SYSTEM ONLINE | CPU: {cpu}% | RAM: {ram}%"
        )

    def add_message(self, message):

        cursor = self.chat.textCursor()

        cursor.movePosition(
            QTextCursor.MoveOperation.End
        )

        cursor.insertText(
            "\n\n" + message
        )

        self.chat.setTextCursor(cursor)

        self.chat.ensureCursorVisible()

    def open_module(self, name):

        if name == "AI Chat":

            self.command.setFocus()

        elif name == "Voice Assistant":

            self.start_voice()

        elif name == "AI Memory":
            self.open_memory_panel()

        elif name == "Camera Vision":
            self.open_camera_menu()

        elif name == "AI Vision":
            if self.worker is not None or self.camera_process is not None or self.closing:
                self.add_message("SHIVA AI: Stop Assistant and wait until READY first.")
                return
            self.add_message("SHIVA AI: Screen capture in 5 seconds. Open the window you want to analyze. Avoid private information.")
            self.start_worker(question="explain my screen")

        else:

            self.add_message(
                f"SHIVA AI: {name} module "
                "is under development."
            )

    def open_memory_panel(self):
        if self.worker is not None or self.camera_process is not None or self.closing:
            self.add_message("SHIVA AI: Stop Assistant and wait until READY first.")
            return
        from memory.memory_manager import (create_database, save_memory, recall_memory,
            get_all_memories, delete_memory, get_chat_history)
        dialog = QDialog(self)
        dialog.setWindowTitle("SHIVA AI - Local Memory")
        dialog.resize(650, 480)
        layout = QVBoxLayout(dialog)
        layout.addWidget(QLabel("Local memory | Do not store passwords or secrets."))
        key = QLineEdit()
        key.setPlaceholderText("Memory key, e.g. interest")
        value = QLineEdit()
        value.setPlaceholderText("Memory value")
        layout.addWidget(key)
        layout.addWidget(value)
        output = QTextEdit()
        output.setReadOnly(True)
        def action(mode):
            try:
                create_database()
                k = key.text().strip()
                v = value.text().strip()
                if mode in ("Save", "Recall", "Delete") and not k:
                    output.setPlainText("Enter a memory key first.")
                    return
                if mode == "Save":
                    if not v:
                        output.setPlainText("Enter a memory value first.")
                        return
                    output.setPlainText(save_memory(k, v))
                elif mode == "Recall":
                    output.setPlainText(recall_memory(k))
                elif mode == "Delete":
                    if QMessageBox.question(dialog, "Delete memory", f"Delete memory: {k}?") == QMessageBox.StandardButton.Yes:
                        output.setPlainText(delete_memory(k))
                elif mode == "Show All":
                    output.setPlainText("\n".join(f"{k}: {v}" for k,v in get_all_memories()) or "No saved memories.")
                else:
                    output.setPlainText("\n\n".join(f"Question: {q}\nAnswer: {a}\nTime (UTC): {t}" for q,a,t in get_chat_history()) or "No saved conversations.")
            except Exception as e:
                output.setPlainText(f"Memory error: {e}")
        buttons = QGridLayout()
        for i, mode in enumerate(("Save", "Recall", "Delete", "Show All", "Chat History")):
            button = QPushButton(mode)
            button.clicked.connect(lambda checked=False, m=mode: action(m))
            buttons.addWidget(button, i // 3, i % 3)
        layout.addLayout(buttons)
        layout.addWidget(output, 1)
        action("Show All")
        dialog.exec()

    def open_camera_menu(self):
        if self.worker is not None or self.camera_process is not None or self.closing:
            self.add_message("SHIVA AI: Stop Assistant and wait until READY first.")
            return
        modes = {
            "Face Detection / Live Preview": "camera_vision.py",
            "Object Detection": "object_detection.py",
            "Camera OCR": "camera_ocr.py",
            "AI Scene Analysis (voice uses internet)": "live_ai_vision.py",
            "Combined Vision (experimental OCR)": "combined_vision.py",
        }
        mode, ok = QInputDialog.getItem(self, "Camera Vision", "Choose camera mode (camera opens on OK):", list(modes), 0, False)
        if not ok:
            return
        from core.runtime_paths import get_app_root
        root = get_app_root()
        script = root / "vision" / modes[mode]
        if not getattr(sys, "frozen", False) and not script.is_file():
            self.add_message(f"SHIVA AI: Missing file: {script.name}")
            return
        # Camera Privacy Protection
        from security.confirmation import confirm_action
        from security.audit_logger import log_action

        log_action("Camera access", "CONFIRMATION_REQUIRED")

        try:
            approved = confirm_action("Open Camera - " + mode)
        except Exception:
            approved = False

        if not approved:
            log_action("Camera access", "DENIED")
            self.add_message("SHIVA AI: Camera permission denied.")
            return

        log_action("Camera access", "APPROVED")

        process = QProcess(self)
        self.camera_process = process
        process.setWorkingDirectory(str(root))
        from PySide6.QtCore import QProcessEnvironment
        env = QProcessEnvironment.systemEnvironment()
        env.insert("PYTHONPATH", str(root))
        env.insert("PYTHONIOENCODING", "utf-8")
        process.setProcessEnvironment(env)
        process.setProcessChannelMode(QProcess.ProcessChannelMode.MergedChannels)
        process.readyReadStandardOutput.connect(self.camera_output)
        process.finished.connect(self.camera_finished)
        process.errorOccurred.connect(self.camera_error)
        self.set_busy(True)
        self.update_ai_status("CAMERA ACTIVE")
        self.add_message(f"SHIVA AI: Starting {mode}. Use Esc or Stop Assistant to stop. OCR results may be inaccurate.")
        if getattr(sys, "frozen", False):
            process.start(
                sys.executable,
                ["--camera-mode", script.name]
            )
        else:
            process.start(
                sys.executable,
                ["-u", str(script)]
            )

    def camera_output(self):
        if self.camera_process is not None:
            text = bytes(self.camera_process.readAllStandardOutput()).decode("utf-8", errors="replace").strip()
            if text:
                self.add_message(text)

    def camera_error(self, error):
        if self.camera_process is not None:
            self.add_message("Camera process: " + self.camera_process.errorString())
            if error == QProcess.ProcessError.FailedToStart:
                self.camera_finished()

    def camera_finished(self, *args):
        if self.camera_process is None:
            return
        self.camera_output()
        self.camera_process.deleteLater()
        self.camera_process = None
        self.add_message("SHIVA AI: Camera session ended.")
        if self.closing:
            self.close()
            return
        self.set_busy(False)
        self.update_ai_status("READY")
        self.core.setText("SHIVA\nAI CORE")

    def stop_camera(self):
        process = self.camera_process
        if process is not None:
            process.terminate()
            QTimer.singleShot(1500, lambda: self.force_stop_camera(process))

    def force_stop_camera(self, process):
        if self.camera_process is process:
            process.kill()

    def update_ai_status(self, status):

        if self.closing:
            return

        self.ai_status.setText(
            f"AI BRAIN: {status}"
        )

        self.core.setText(
            "SHIVA\n" + ("READY" if status == "READY" else "ACTIVE")
        )

    def set_busy(self, busy):

        self.command.setEnabled(not busy)

        self.send_button.setEnabled(not busy)

        self.mic_button.setEnabled(not busy)

        self.language.setEnabled(not busy)

        self.voice_toggle.setEnabled(not busy)
        self.memory_toggle.setEnabled(not busy)
        self.ai_mode.setEnabled(not busy)

    def toggle_wake(self):
        if self.wake_enabled:
            self.stop_assistant()
        elif self.worker is None and self.camera_process is None and not self.closing:
            self.wake_enabled = True
            self.wake_button.setText("Wake Word ON - Click to disable")
            self.start_worker(wake_mode=True)

    def stop_assistant(self):

        from security.audit_logger import log_action

        self.wake_enabled = False

        self.wake_button.setText(
            "Wake Word OFF - Click to enable"
        )

        if self.worker is not None:
            self.worker.requestInterruption()

        self.stop_camera()

        log_action("Emergency Stop", "REQUESTED")

        if self.worker is not None or self.camera_process is not None:

            self.update_ai_status("STOPPING")

            self.add_message(
                "SHIVA AI: Emergency Stop requested. "
                "Waiting for active operations to finish."
            )

        else:

            self.update_ai_status("READY")

            self.add_message(
                "SHIVA AI: Assistant stopped."
            )

    def start_worker(
        self,
        question="",
        voice_mode=False,
        wake_mode=False
    ):

        if self.worker is not None or self.camera_process is not None or self.closing:
            return

        self.set_busy(True)

        self.worker = AIWorker(
            question=question,
            voice_mode=voice_mode,
            language=self.language.currentData(),
            voice_enabled=self.voice_toggle.isChecked(),
            wake_mode=wake_mode
        )

        self.worker.status_changed.connect(
            self.update_ai_status
        )

        self.worker.user_text.connect(
            self.show_user_voice
        )

        self.worker.response_ready.connect(
            self.show_response
        )

        self.worker.stop_requested.connect(self.stop_assistant)

        self.worker.finished.connect(
            self.finish_request
        )

        self.worker.start()

    def send_command(self):

        if self.worker is not None or self.camera_process is not None or self.closing:
            return

        question = self.command.text().strip()

        if not question:
            return

        self.add_message(
            f"You: {question}"
        )

        self.command.clear()

        self.start_worker(
            question=question
        )

    def start_voice(self):

        if self.worker is not None or self.camera_process is not None or self.closing:
            return

        self.add_message(
            "SHIVA AI: Listening... Speak now."
        )

        self.start_worker(
            voice_mode=True
        )

    def show_user_voice(self, text):

        self.add_message(
            f"You (Voice): {text}"
        )

    def show_response(self, answer):
        self.sync_memory_toggle()

        self.add_message(
            f"SHIVA AI: {answer}"
        )

    def finish_request(self):

        self.worker.deleteLater()

        self.worker = None
        self.sync_memory_toggle()

        if self.closing:

            self.close()
            return

        if self.wake_enabled:
            self.start_worker(wake_mode=True)
            return

        self.set_busy(False)

        self.core.setText(
            "SHIVA\nAI CORE"
        )

        self.ai_status.setText(
            "AI BRAIN: READY"
        )

        self.command.setFocus()

    def closeEvent(self, event):
        if self.camera_process is not None:
            self.closing = True
            self.stop_camera()
            event.ignore()
            return

        if self.worker is not None:

            self.closing = True
            self.wake_enabled = False

            self.worker.requestInterruption()

            self.ai_status.setText(
                "SHIVA AI: CLOSING..."
            )

            self.set_busy(True)

            event.ignore()

        else:

            event.accept()


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = ShivaAI()

    window.show()

    sys.exit(app.exec())
