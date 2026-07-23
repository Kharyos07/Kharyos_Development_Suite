Dataset Preparation Utilities
This repository contains utility scripts designed to assist with preprocessing datasets, particularly for image and video-based machine learning workflows.

Overview of Files
vid_to_frames.py
Purpose:
Extracts individual frames from a selected video file and saves them as JPEG images.

Features:

Graphical file picker via tkinter.

Supports common video formats: .mp4, .avi, .mov, .mkv, etc.

Outputs frames to a subfolder in the output/ directory, named after the original video file.

Filenames follow the pattern: <video_filename>_frame_XXXXXX.jpg.

sub_to_main.py
Purpose:
Consolidates .jpg image files from all subdirectories of a given source folder into a single target folder.

Features:

Automatically renames files to avoid overwriting duplicates.

Preserves original files’ content.

Useful for flattening directory structures.

divide_dataset.py
Purpose:
Randomly moves a specified percentage of image files from a given folder to a new subfolder.

Features:

Supports a wide range of image formats: .jpg, .png, .bmp, .gif, etc.

Creates a destination folder named <original_folder>_<percentage>.

Useful for creating train/test or train/validation splits.

Requirements
Python 3.x

OpenCV (opencv-python)

tkinter (usually bundled with standard Python distributions)

You can install OpenCV via pip if not already installed:

bash
Copy
Edit
pip install opencv-python
Usage
Each script can be run independently depending on your preprocessing needs. Ensure required dependencies are installed before execution.