import os
import shutil

# Set your source directory (with subfolders) and target directory
source_dir = "output/Hanging-set-2"
target_dir = "Hanging-set-2_full"

# Create the target folder if it doesn't exist
os.makedirs(target_dir, exist_ok=True)

# Walk through all subdirectories
for root, dirs, files in os.walk(source_dir):
    for file in files:
        if file.lower().endswith(".jpg"):
            source_path = os.path.join(root, file)
            target_path = os.path.join(target_dir, file)

            # Avoid overwriting by renaming if the file already exists
            base, ext = os.path.splitext(file)
            count = 1
            while os.path.exists(target_path):
                target_path = os.path.join(target_dir, f"{base}_{count}{ext}")
                count += 1

            # Move the file
            shutil.move(source_path, target_path)
            print(f"Moved: {source_path} -> {target_path}")
