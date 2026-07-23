#!/bin/bash
# === YOLOv8 Training Runner (Linux/macOS) ===

# Set your variables here
MODEL_SIZE="yolov8n"
DATASET_PATH="yolov8_dataset/dataset.yaml"
EPOCHS=100

# Activate venv
source venv/bin/activate

# Run training
python3 train_yolov8.py --model "$MODEL_SIZE" --data "$DATASET_PATH" --epochs "$EPOCHS"
