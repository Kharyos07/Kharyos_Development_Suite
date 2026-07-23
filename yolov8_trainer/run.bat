@echo off
REM === YOLOv8 Training Runner (Windows) ===

REM Set your variables here
set MODEL_SIZE=yolov8n
set DATASET_PATH=dataset\yolov8_hanging_dataset\dataset.yaml
set EPOCHS=3

REM Activate venv
call venv\Scripts\activate

REM Run training
python train_yolov8.py --model %MODEL_SIZE% --data %DATASET_PATH% --epochs %EPOCHS%
