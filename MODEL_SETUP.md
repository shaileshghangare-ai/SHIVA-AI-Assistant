\# SHIVA AI – Model Installation Guide



\## 1. Local AI Model



Install Ollama from:



https://ollama.com/download



Download the Qwen model:



```powershell

ollama pull qwen2.5:1.5b

```



Verify installation:



```powershell

ollama list

```



\## 2. Vosk Wake Word Model



Download `vosk-model-small-en-us-0.15` from:



https://alphacephei.com/vosk/models



Extract the model into:



`models/vosk-model-small-en-us-0.15/`



\## 3. Face Detection Model



Download `haarcascade\_frontalface\_default.xml` from:



https://github.com/opencv/opencv/tree/master/data/haarcascades



Place the file inside:



`models/face\_detection/`



\## 4. Object Detection Model



Download the YOLOv4-Tiny model files from the Darknet project:



https://github.com/AlexeyAB/darknet



Required files:



\- yolov4-tiny.weights

\- yolov4-tiny.cfg

\- coco.names



Place all three files inside:



`models/object\_detection/`



\## 5. Tesseract OCR



Installation information:



https://github.com/tesseract-ocr/tesseract



Install Tesseract for Windows and configure its executable path.



Verify installation:



```powershell

tesseract --version

```



\## 6. FFmpeg



Download from:



https://ffmpeg.org/download.html



Add the FFmpeg bin directory to the Windows PATH.



Verify installation:



```powershell

ffmpeg -version

```



\## 7. Required Model Directory Structure



```text

models/

├── vosk-model-small-en-us-0.15/

├── face\_detection/

│   └── haarcascade\_frontalface\_default.xml

└── object\_detection/

&#x20;   ├── yolov4-tiny.weights

&#x20;   ├── yolov4-tiny.cfg

&#x20;   └── coco.names

```



\## Important Notes



\- AI models are not included in the source repository.

\- Third-party models and libraries remain subject to their respective licenses.

\- Microphone device indexes may require adjustment for different computers.

\- Internet access is required for online AI and speech services.

\- English OCR is supported with the current configuration.

\- Model availability and external installation requirements may change.

