import os
import shutil
import random

def move_percentage_of_images(src_folder, percentage):
    # Sanity check
    if not os.path.isdir(src_folder):
        raise ValueError(f"Source folder '{src_folder}' does not exist.")

    # Get all image files in folder
    image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff', '.webp'}
    all_files = [f for f in os.listdir(src_folder) if os.path.isfile(os.path.join(src_folder, f))]
    image_files = [f for f in all_files if os.path.splitext(f)[1].lower() in image_extensions]

    if not image_files:
        print("No image files found in the folder.")
        return

    # Calculate number of images to move
    num_to_move = int(len(image_files) * (percentage / 100.0))
    selected_files = random.sample(image_files, num_to_move)

    # Create destination folder
    folder_name = os.path.basename(os.path.normpath(src_folder))
    dest_folder = f"{src_folder}_{int(percentage)}"
    os.makedirs(dest_folder, exist_ok=True)

    # Move files
    for file_name in selected_files:
        shutil.move(os.path.join(src_folder, file_name), os.path.join(dest_folder, file_name))

    print(f"Moved {len(selected_files)} images to '{dest_folder}'.")

# Example usage:
move_percentage_of_images("Hanging-set-2_full_40", 50)
