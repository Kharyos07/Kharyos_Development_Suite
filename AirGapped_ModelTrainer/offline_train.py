from ultralytics import YOLO
import os

# Disable remote telemetry and integrations
os.environ["WANDB_MODE"] = "disabled"
os.environ["YOLO_VERBOSE"] = "False"

def train():
    # 1. Load the local weights we brought over
    model = YOLO("/usr/src/app/code/yolov8n.pt") 

    # 2. Train using the dataset mapped to the container
    results = model.train(
        data="/usr/src/app/data/data.yaml", # Path inside the Docker container
        epochs=100,
        imgsz=640,
        batch=16,
        device=0,
        project="/usr/src/app/code/runs",   # Save weights back to our code folder
        name="airgapped_training_v1",
        exist_ok=True,
        cache=True
    )

if __name__ == "__main__":
    train()