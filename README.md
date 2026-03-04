# YOLO Live Detection with OpenCV

This project performs live object detection using a YOLO model (.pt file) and OpenCV.

## Setup Instructions

### Step 1: Create Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

Or simply run:
```cmd
setup_env.bat
```

### Step 2: Install Dependencies

Once the virtual environment is activated, install the required packages:

```bash
pip install -r requirements.txt
```

### Step 3: Run the Program

Make sure your YOLO model file (`best.pt`) is in the same directory, then run:

```bash
python main.py
```

## Usage

- The program will open your webcam and start live detection
- Press **'q'** key to quit the application
- The model file (`best.pt`) should be in the same directory as `main.py`

## Requirements

- Python 3.8 or higher
- Webcam/camera connected to your computer
- YOLO model file (best.pt)

## Troubleshooting

- If the webcam doesn't open, try changing the camera index in `main.py` (line 15): `cv2.VideoCapture(1)` instead of `cv2.VideoCapture(0)`
- Make sure the model file path is correct
- Ensure all dependencies are installed in the virtual environment

