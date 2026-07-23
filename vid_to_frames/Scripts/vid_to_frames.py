import cv2
import os
import tkinter as tk
from tkinter import filedialog, messagebox
import traceback

def select_video_file():
    root = tk.Tk()
    root.withdraw()
    file_path = filedialog.askopenfilename(
        title="Select a video file",
        filetypes=[("Video Files", "*.mp4 *.avi *.mov *.mkv *.flv *.wmv *.webm")]
    )
    return file_path

def extract_frames(video_path, output_folder,video_filename):
    try:
        if not os.path.exists(video_path):
            raise FileNotFoundError(f"File not found: {video_path}")
        
        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            raise IOError("Could not open video file.")

        os.makedirs(output_folder, exist_ok=True)
        
        frame_count = 0
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            frame_filename = os.path.join(output_folder, f"{video_filename}_frame_{frame_count:06d}.jpg")
            cv2.imwrite(frame_filename, frame)
            frame_count += 1

        cap.release()
        print(f"Extracted {frame_count} frames to: {output_folder}")

    except Exception as e:
        print("An error occurred during frame extraction:")
        traceback.print_exc()

def main():
    print("Select a video file to convert into frames...")
    video_path = select_video_file()
    
    if not video_path:
        print("No file selected. Exiting.")
        return
    print("Extracting...")
    
    video_filename = os.path.splitext(os.path.basename(video_path))[0]
    
    # Ensure 'output' directory exists and use it as the base
    base_output_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(base_output_dir, exist_ok=True)
    
    output_folder = os.path.join(base_output_dir, f"{video_filename}_frames")

    extract_frames(video_path, output_folder,video_filename)

if __name__ == "__main__":
    main()
