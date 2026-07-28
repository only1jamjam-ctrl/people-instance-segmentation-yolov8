import cv2
from PIL import Image
import os

# Input and output paths
video_path = "outputs/demo_video/demovideo.avi"
output_path = "assets/demo.gif"

# Ensure assets folder exists
os.makedirs("assets", exist_ok=True)

# Open video
cap = cv2.VideoCapture(video_path)

frames = []
frame_count = 0
skip_frames = 4  # Keep every 2nd frame to reduce GIF size

while True:
    ret, frame = cap.read()
    if not ret:
        break

    if frame_count % skip_frames == 0:
        # Convert BGR to RGB
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Resize for GitHub
        image = Image.fromarray(frame)
        image.thumbnail((600, 338))

        frames.append(image)

    frame_count += 1

cap.release()

if frames:
    frames[0].save(
        output_path,
        save_all=True,
        append_images=frames[1:],
        duration=120,   # milliseconds between frames
        loop=0,
        optimize=True,
    )
    print(f"GIF saved to: {output_path}")
else:
    print("No frames extracted.")