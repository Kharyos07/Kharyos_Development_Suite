# YOLOv8 Training Pipeline (Hanging Detection)

This project is a ready-to-run training setup for YOLOv8 using Python and virtual environments. It works seamlessly on **Windows** for test runs and **Linux servers** for full-scale training.

---

## Features

- Train any YOLOv8 model (`n`, `s`, `m`, `l`, `x`)
- Virtual environment setup with frozen dependencies
- Works on both CPU and GPU
- Separate helper scripts for Windows (`run.bat`) and Linux (`run.sh`)
- Clean project layout ready for GitHub or zip transfer
- Dataset directory excluded from Git and `.zip` but preserved structurally

---

##  Required Datset Structure

yolov8_trainer/
├── dataset/
│   └── yolov8_hanging_dataset/
│       ├── dataset.yaml          # defines train/val/test split and class names
│       ├── train/
│       │   ├── images/
│       │   │   └── *.jpg         # training images
│       │   └── labels/
│       │       └── *.txt         # YOLO-format annotations
│       ├── val/
│       │   ├── images/
│       │   └── labels/
│       └── test/                 
│           ├── images/
│           └── labels/

# Example dataset.yaml

path: dataset/yolov8_hanging_dataset   # relative path to dataset root
train: train/images
val: val/images
test: test/images                      # optional

nc: 1
names: ["Hanging"]



##  How to Run
#  Windows
Open PowerShell in the project directory.

Edit run.bat to configure:

set MODEL_SIZE=yolov8n
set DATASET_PATH=dataset/yolov8_hanging_dataset/dataset.yaml
set EPOCHS=3

Then run:
.\run.bat

#  Linux / macOS / Server
Upload the project (excluding dataset).

Upload dataset separately and place it inside dataset/.

Edit run.sh to configure:

MODEL_SIZE="yolov8x"
DATASET_PATH="dataset/yolov8_hanging_dataset/dataset.yaml"
EPOCHS=100

Make script executable:
chmod +x run.sh

Then run:
./run.sh

##  Testing & Production
For quick testing on CPU: use yolov8n with --epochs 3

For full runs on GPU servers: use yolov8x with --epochs 100+

##  Updating requirements.txt
After a successful test or final run, you can manually freeze packages:

# Inside your virtualenv
pip freeze > requirements.txt


##  Output Directory
After training, YOLOv8 stores everything under:

runs/train/yolov8x_100epochs/
├── weights/
│   ├── best.pt       #  Best performing model
│   └── last.pt
├── results.png       #  Training curves
└── ...

##  Packaging for Server Transfer
Use this command to zip the project (excluding dataset, venv, and training outputs):

zip -r yolov8_trainer.zip . -x "venv/*" "dataset/*" "runs/*" "*.cache" "*.jpg" "*.png" "__pycache__/*" ".DS_Store"

