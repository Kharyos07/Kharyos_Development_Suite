#!/bin/bash

# --- Configuration ---
#Just change this path to point to your dataset's .yaml file
export DATASET_PATH="/home/ubuntu/bisleri/Mridul/Dataset/Arc_New_Grayscale_dataset/Arc_New_Grayscale_dataset/dataset.yaml"

# You can also change these if needed
export EPOCHS="47"
export MODEL_NAME="yolov8n.pt"

# <<< NEW STEP: Install dependencies from requirements.txt >>>
echo "📦 Installing dependencies..."
pip3 install -r requirements.txt

# --- Script Execution ---
echo "Starting training run with the following settings:"
echo "Dataset: $DATASET_PATH"
echo "Epochs: $EPOCHS"
echo "Model: $MODEL_NAME"
echo "----------------------------------------------------"

# Run the python script
python3 train.py

echo "Training script finished."