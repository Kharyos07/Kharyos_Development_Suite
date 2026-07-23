import os
import random
import shutil
from pathlib import Path
from PIL import Image

#run - python prep_yolov8_dataset.py

# CONFIGURATION
SOURCE_DIR = r"dataset\arc"
OUTPUT_DIR = "Arc_New_Grayscale_dataset"
IMAGE_EXTS = ['.jpg', '.jpeg', '.png']
TARGET_SIZE = (640, 640)
SPLIT_RATIO = {'train': 0.8, 'val': 0.05, 'test': 0.15}
CONVERT_TO_GRAYSCALE = True

def get_image_annotation_pairs(src_dir):
    image_paths = [f for f in Path(src_dir).glob("*") if f.suffix.lower() in IMAGE_EXTS]
    pairs = []

    for img_path in image_paths:
        ann_path = img_path.with_suffix('.txt')
        if not ann_path.exists():
            ann_path.write_text("")  # Creates empty .txt if missing
        pairs.append((img_path, ann_path))

    return pairs

def resize_and_copy(pairs, temp_dir):
    resized_pairs = []
    temp_dir.mkdir(exist_ok=True)

    for img_path, ann_path in pairs:
        new_img = temp_dir / img_path.name
        new_ann = temp_dir / ann_path.name

        img = Image.open(img_path)
        
        if CONVERT_TO_GRAYSCALE:
            # Convert to grayscale ("L" mode), then convert back to "RGB"
            # This creates a 3-channel grayscale image, which is what YOLO expects.
            img = img.convert("L").convert("RGB")
        else:
            # Ensure image is in RGB format if not converting to grayscale
            img = img.convert("RGB")
             
        img = img.resize(TARGET_SIZE, resample=Image.BILINEAR)
        img.save(new_img)

        shutil.copy(ann_path, new_ann)
        resized_pairs.append((new_img, new_ann))

    return resized_pairs

def split_dataset(pairs):
    random.shuffle(pairs)
    total = len(pairs)
    n_train = int(total * SPLIT_RATIO['train'])
    n_val = int(total * SPLIT_RATIO['val'])
    return {
        'train': pairs[:n_train],
        'val': pairs[n_train:n_train + n_val],
        'test': pairs[n_train + n_val:]
    }

def organize_yolo_structure(splits, output_dir):
    for split, items in splits.items():
        img_dir = Path(output_dir) / split / 'images'
        lbl_dir = Path(output_dir) / split / 'labels'
        img_dir.mkdir(parents=True, exist_ok=True)
        lbl_dir.mkdir(parents=True, exist_ok=True)
        for img_path, ann_path in items:
            shutil.copy(img_path, img_dir / img_path.name)
            shutil.copy(ann_path, lbl_dir / ann_path.name)

def extract_classes(pairs):
    class_ids = set()
    for _, ann_path in pairs:
        with open(ann_path, 'r') as f:
            for line in f:
                parts = line.strip().split()
                if parts:
                    class_ids.add(int(parts[0]))
    return sorted(list(class_ids))

def write_dataset_yaml(output_dir, class_ids):
    yaml_path = Path(output_dir) / 'dataset.yaml'
    
    class_file = Path(SOURCE_DIR) / "classes.txt"
    
    if class_file.exists():
        class_names = class_file.read_text().splitlines()
    else:
        class_names = [f"class_{i}" for i in class_ids]
    
    with open(yaml_path, 'w') as f:
        f.write(f"path: {Path(output_dir).resolve()}\n")
        f.write("train: train/images\n")
        f.write("val: val/images\n")
        f.write("test: test/images\n")
        f.write(f"nc: {len(class_names)}\n")
        f.write("names: [" + ", ".join(f'"{name}"' for name in class_names) + "]\n")

def main():
    print("[INFO] Loading image-annotation pairs...")
    raw_pairs = get_image_annotation_pairs(SOURCE_DIR)

    print(f"[INFO] Preprocessing images {TARGET_SIZE}...")
    temp_dir = Path("temp_resized")
    resized_pairs = resize_and_copy(raw_pairs, temp_dir)

    print("[INFO] Splitting dataset...")
    splits = split_dataset(resized_pairs)

    print("[INFO] Organizing YOLOv8 structure...")
    organize_yolo_structure(splits, OUTPUT_DIR)

    print("[INFO] Generating dataset.yaml...")
    class_ids = extract_classes(resized_pairs)
    write_dataset_yaml(OUTPUT_DIR, class_ids)
    
    print("[INFO] Cleaning up temporary directory...")
    if temp_dir.exists():
        shutil.rmtree(temp_dir)

    print(f"[DONE] YOLOv8 dataset is ready at: {Path(OUTPUT_DIR).resolve()}")

if __name__ == "__main__":
    main()
