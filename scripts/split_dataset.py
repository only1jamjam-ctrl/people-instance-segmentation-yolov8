from pathlib import Path
from shutil import copy2
import random

random.seed(42)

IMAGE_DIR = Path("data/images")
LABEL_DIR = Path("data/labels")

TRAIN_RATIO = 0.70
VAL_RATIO = 0.20
TEST_RATIO = 0.10

# --------------------------------------------------
# Collect only root images
# --------------------------------------------------

image_files = []

for ext in ("*.jpg", "*.jpeg", "*.png"):
    image_files.extend(IMAGE_DIR.glob(ext))

image_files = sorted(image_files)
random.shuffle(image_files)

total = len(image_files)

train_end = int(total * TRAIN_RATIO)
val_end = train_end + int(total * VAL_RATIO)

splits = {
    "train": image_files[:train_end],
    "val": image_files[train_end:val_end],
    "test": image_files[val_end:]
}

# --------------------------------------------------
# Create folders
# --------------------------------------------------

for split in splits:

    (IMAGE_DIR / split).mkdir(parents=True, exist_ok=True)
    (LABEL_DIR / split).mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# Copy files
# --------------------------------------------------

missing = 0

for split_name, files in splits.items():

    print(f"\nProcessing {split_name}...")

    for image_path in files:

        label_path = LABEL_DIR / f"{image_path.stem}.txt"

        if not label_path.exists():

            print(f"Missing label: {label_path.name}")
            missing += 1
            continue

        copy2(
            image_path,
            IMAGE_DIR / split_name / image_path.name
        )

        copy2(
            label_path,
            LABEL_DIR / split_name / label_path.name
        )

print("\n" + "=" * 50)
print("DATASET SPLIT COMPLETE")
print("=" * 50)

print(f"Total Images : {total}")
print(f"Train        : {len(splits['train'])}")
print(f"Validation   : {len(splits['val'])}")
print(f"Test         : {len(splits['test'])}")
print(f"Missing      : {missing}")