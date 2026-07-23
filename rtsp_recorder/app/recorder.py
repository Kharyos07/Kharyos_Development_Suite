# import cv2

# def record_rtsp(rtsp_url: str, output_path: str, duration: int = 10):
#     cap = cv2.VideoCapture(rtsp_url)
#     if not cap.isOpened():
#         raise RuntimeError("Failed to open RTSP stream")

#     # Get properties
#     fps = int(cap.get(cv2.CAP_PROP_FPS)) or 25
#     width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
#     height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

#     # Define the codec and VideoWriter
#     fourcc = cv2.VideoWriter_fourcc(*'mp4v')
#     out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

#     frame_count = 0
#     max_frames = fps * duration

#     while frame_count < max_frames:
#         ret, frame = cap.read()
#         if not ret:
#             break
#         out.write(frame)
#         frame_count += 1

#     cap.release()
#     out.release()
import ffmpeg
import subprocess

def record_rtsp(rtsp_url: str, output_path: str, duration: int = 10):
    try:
        print(f"Starting recording: {rtsp_url} for {duration}s to {output_path}")
        (
            ffmpeg
            .input(
                rtsp_url,
                t=duration,
                rtsp_transport='tcp'
            )
            .output(
                output_path,
                vcodec='libx264',  # force re-encode
                acodec='aac',
                format='mp4',
                preset='ultrafast'  # fast encoding
            )
            .overwrite_output()
            .run(capture_stdout=True, capture_stderr=True)
        )
        print("✅ Recording finished successfully.")
    except ffmpeg.Error as e:
        print("❌ FFmpeg failed:")
        print(e.stderr.decode())
        raise RuntimeError("FFmpeg error: " + e.stderr.decode())