\# SHIVA AI – Personal AI Assistant



\*\*Version 1.0.1 | Windows Desktop Assistant\*\*



SHIVA AI is a hybrid personal AI assistant designed for Windows, combining local artificial intelligence, cloud AI, voice interaction, computer automation, and security controls in a desktop application.



\## Key Features



\- Hybrid AI – Local Ollama and Google Gemini

\- English, Hindi and Hinglish text interaction

\- Voice recognition and text-to-speech

\- "Hey Shiva" wake word detection

\- Continuous voice conversation

\- Windows application control

\- Browser automation

\- Smart file management

\- Persistent AI memory

\- Conversation history

\- Smart reminders

\- Screen reading and OCR

\- Camera vision and face detection

\- Real-time object detection

\- CPU and RAM monitoring

\- Security confirmation prompts

\- Security audit logging

\- Emergency stop controls



\## Technology Stack



| Component | Technology |

|---|---|

| Programming Language | Python 3.12 |

| Desktop GUI | PySide6 |

| Local AI | Ollama – Qwen 2.5 1.5B |

| Cloud AI | Google Gemini |

| Voice Recognition | SpeechRecognition |

| Wake Word | Vosk |

| Voice Output | Edge TTS, pyttsx3 |

| Computer Vision | OpenCV |

| Object Detection | YOLOv4-Tiny |

| OCR | Tesseract |

| Database | SQLite |

| System Monitoring | psutil |

| Desktop Packaging | PyInstaller |



\## System Requirements



\- Windows 10 or Windows 11

\- Python 3.12

\- 8 GB RAM recommended for basic usage

\- Microphone for voice commands

\- Webcam for camera features

\- Ollama for local AI

\- FFmpeg and Tesseract OCR

\- Internet connection for cloud AI and online speech services



\## Installation



Clone the repository and open its directory in PowerShell.



Create a virtual environment:



```powershell

python -m venv venv

```



Activate the environment:



```powershell

.\\venv\\Scripts\\Activate.ps1

```



Install dependencies:



```powershell

python -m pip install -r requirements.txt

```



Install Ollama and download the local AI model:



```powershell

ollama pull qwen2.5:1.5b

```



Install the required external tools and vision models before using the corresponding features.



\## Cloud AI Configuration



Create a local `.env` file containing:



```env

GEMINI\_API\_KEY=your\_api\_key\_here

```



Never share or commit your actual API key.



\## Run SHIVA AI



```powershell

python main.py

```



\## Example Commands



\- What is Cyber Security?

\- Open Calculator

\- Open Notepad

\- Open YouTube

\- System Status

\- Battery Status

\- Increase Volume

\- Create Folder TestProject

\- Show Files

\- Remember skill = Python

\- Recall skill

\- Remind me in 5 minutes to drink water

\- Show Reminders

\- Read My Screen

\- Stop Listening



\## Project Structure



```text

SHIVA-AI/

├── assets/

├── automation/

├── core/

├── memory/

├── reminders/

├── security/

├── vision/

├── voice/

├── main.py

├── requirements.txt

├── .gitignore

└── README.md

```



\## Security and Privacy



\- Confirmation prompts for supported sensitive actions

\- Restricted destructive commands

\- Workspace-based file management

\- Local SQLite memory storage

\- Optional cloud AI processing

\- Security event logging

\- Cooperative emergency stop

\- Private configuration files excluded from version control



\## Current Limitations



\- Some voice services require internet access.

\- Local AI response quality depends on the installed model.

\- OCR accuracy depends on image quality.

\- Microphone configuration may vary between computers.

\- Reminders require the assistant service to be running.

\- Additional vision and wake-word models must be installed separately.

\- Emergency stop may not immediately interrupt blocking operations.

\- Security controls have not undergone a comprehensive independent audit.



\## Future Roadmap – Version 2.0



\- Holographic Command Center

\- Animated AI reactor

\- Real-time voice visualization

\- Enhanced multilingual voice interaction

\- Advanced system monitoring

\- Improved AI memory

\- Performance and cinematic modes

\- Improved automation and security



\## Developer



\*\*Shailesh Ghangare\*\*



Python | Artificial Intelligence | Cybersecurity | Windows Automation



\---



SHIVA AI is an independent personal AI assistant project built for learning, productivity, and responsible computer automation.



## Changelog

### Version 1.0.1

- Fixed Hindi YouTube voice command recognition.
- Added additional Hindi and Hinglish YouTube aliases.
- Passed all six browser command matching tests.
- Passed all four live Hindi voice tests.
- Updated dashboard version to 1.0.1.
