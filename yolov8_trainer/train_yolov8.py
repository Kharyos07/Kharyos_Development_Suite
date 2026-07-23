import argparse
import subprocess
import sys
import os
from pathlib import Path

def create_virtualenv():
    venv_path = Path("venv")
    pip_exec = venv_path / ("Scripts" if os.name == "nt" else "bin") / "pip"
    req_file = Path("requirements.txt")

    if not venv_path.exists():
        print("[INFO] Creating virtual environment...")
        subprocess.run([sys.executable, "-m", "venv", str(venv_path)])

        print("[INFO] Upgrading pip...")
        subprocess.run([str(pip_exec), "install", "--upgrade", "pip"])

        if req_file.exists():
            print(f"[INFO] Installing dependencies from {req_file}...")
            subprocess.run([str(pip_exec), "install", "-r", str(req_file)])
        else:
            print("[WARNING] requirements.txt not found. Installing Ultralytics only.")
            subprocess.run([str(pip_exec), "install", "ultralytics"])
    else:
        print("[INFO] Virtual environment already exists. Skipping creation.")

def train_yolo(model_size, data_yaml, epochs, image_size):
    from ultralytics import YOLO

    model = YOLO(f"{model_size}.pt")
    print(f"[INFO] Training {model_size} for {epochs} epochs...")

    results = model.train(
        data=data_yaml,
        epochs=epochs,
        imgsz=image_size,
        project="runs/train",
        name=f"{model_size}_{epochs}epochs",
        save=True,
        save_period=1,
        exist_ok=True,
    )

    best_model = Path(results.save_dir) / "weights" / "best.pt"
    print("\n✅ Training complete.")
    print(f"📦 Best model saved at: {best_model.resolve()}")
    print(f"📊 Results:\n{results}")

def main():
    parser = argparse.ArgumentParser(description="Train YOLOv8 model with venv support")
    parser.add_argument("--model", default="yolov8n", choices=["yolov8n", "yolov8s", "yolov8m", "yolov8l", "yolov8x"])
    parser.add_argument("--data", required=True, help="Path to dataset.yaml")
    parser.add_argument("--epochs", type=int, default=3)
    parser.add_argument("--imgsz", type=int, default=1280)
    args = parser.parse_args()

    create_virtualenv()

    # Reminder to activate the venv
    if os.name == "nt":
        print("\n➡️  Activate venv: venv\\Scripts\\activate")
    else:
        print("\n➡️  Activate venv: source venv/bin/activate")

    # Run training (must be done inside venv)
    train_yolo(args.model, args.data, args.epochs, args.imgsz)

if __name__ == "__main__":
    main()
