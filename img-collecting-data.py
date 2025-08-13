import os
import re
import pandas as pd

# Folder containing subfolders of images

image_root_folder = "images"

# Updated regex pattern to support both int and float for TRACT
pattern = re.compile(
    r'(?P<lat>-?\d+\.\d+),'
    r'(?P<lon>-?\d+\.\d+)_TRACT_'
    r'(?P<tract>\d+(?:\.\d+)?)_HEADING_'
    r'(?P<heading>\d+\.\d+)_ZOOM_'
    r'(?P<zoom>\d+)\.jpg'
)

# Collect metadata
records = []

# Recursively walk through subdirectories
for root, dirs, files in os.walk(image_root_folder):
    for filename in files:
        if filename.lower().endswith(".jpg"):
            match = pattern.match(filename)
            if match:
                lat = float(match.group("lat"))
                lon = float(match.group("lon"))
                tract = float(match.group("tract"))
                heading = float(match.group("heading"))
                zoom = int(match.group("zoom"))

                record = {
                    "filename": filename,
                    "relative_path": os.path.relpath(os.path.join(root, filename), image_root_folder),
                    "latitude": lat,
                    "longitude": lon,
                    "tract": tract,
                    "heading": heading,
                    "zoom": zoom
                }
                records.append(record)
            else:
                print(f"[⚠️ WARNING] Filename did not match pattern: {filename}")

# Create DataFrame
df = pd.DataFrame(records)

# Output path
output_csv = os.path.join(image_root_folder, "images_metadata-test.csv")
df.to_csv(output_csv, index=False)

print(f"✅ Saved {len(df)} image records to {output_csv}")
