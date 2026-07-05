import pandas as pd
import os
import subprocess

# Paths
BASE_DIR = "."
RAW_DIR = os.path.join(BASE_DIR, "raw_videos")
CLIPS_DIR = os.path.join(BASE_DIR, "clips")
CSV_PATH = os.path.join(BASE_DIR, "labels", "timestamps.csv")

# Read your timestamps CSV
df = pd.read_csv(CSV_PATH)

# Counter per label to auto-name clips
counters = {}

for idx, row in df.iterrows():
    video_path = os.path.join(RAW_DIR, row['video_file'])
    label = row['label']        # 'littering' or 'normal'
    start = row['start_time']   # e.g. '00:00:05'
    end = row['end_time']       # e.g. '00:00:08'

    # Auto-name: littering_001.mp4, littering_002.mp4, etc.
    counters[label] = counters.get(label, 0) + 1
    clip_name = f"{label}_{counters[label]:03d}.mp4"
    output_path = os.path.join(CLIPS_DIR, label, clip_name)

    # ffmpeg command — re-encodes for frame-accurate cuts
    command = [
        "ffmpeg",
        "-i", video_path,
        "-ss", start,
        "-to", end,
        "-c:v", "libx264",
        "-c:a", "aac",
        "-y",              # overwrite if exists
        output_path
    ]

    print(f"Extracting: {clip_name} from {row['video_file']} [{start} --> {end}]")
    subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

print("\nAll clips extracted successfully!")
print(f"Littering clips: {counters.get('littering', 0)}")
print(f"Normal clips: {counters.get('normal', 0)}")