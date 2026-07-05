import os
import csv

CLIPS_DIR = "clips"
OUTPUT_CSV = "labels/dataset_labels.csv"

label_map = {"littering": 0, "normal": 1, "litter": 2}
rows = []

for label_name, label_id in label_map.items():
    folder = os.path.join(CLIPS_DIR, label_name)
    for filename in sorted(os.listdir(folder)):
        if filename.endswith(".mp4"):
            clip_path = os.path.join(folder, filename)
            rows.append([clip_path, label_id, label_name])

with open(OUTPUT_CSV, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["clip_path", "label_id", "label_name"])
    writer.writerows(rows)

print(f"Label CSV written with {len(rows)} entries → {OUTPUT_CSV}")