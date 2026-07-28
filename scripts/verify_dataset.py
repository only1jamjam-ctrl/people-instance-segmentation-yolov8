from pathlib import Path

IMAGE_DIR = Path("data/images")
LABEL_DIR = Path("data/labels")

print("=" * 55)
print("VERIFYING DATASET")
print("=" * 55)

total_images = 0
total_labels = 0
empty_labels = 0

for split in ["train", "val", "test"]:

    image_files = []

    for ext in ("*.jpg", "*.jpeg", "*.png"):
        image_files.extend((IMAGE_DIR / split).glob(ext))

    label_files = list((LABEL_DIR / split).glob("*.txt"))

    print(f"\n{split.upper()}")

    print(f"Images : {len(image_files)}")
    print(f"Labels : {len(label_files)}")

    total_images += len(image_files)
    total_labels += len(label_files)

    image_names = {img.stem for img in image_files}
    label_names = {lbl.stem for lbl in label_files}

    missing_labels = image_names - label_names
    missing_images = label_names - image_names

    if missing_labels:
        print(f"Missing Labels : {len(missing_labels)}")

    if missing_images:
        print(f"Missing Images : {len(missing_images)}")

    for label in label_files:
        if label.stat().st_size == 0:
            empty_labels += 1
            print(f"Empty Label: {label}")

print("\n" + "=" * 55)
print("SUMMARY")
print("=" * 55)

print(f"Total Images : {total_images}")
print(f"Total Labels : {total_labels}")
print(f"Empty Labels : {empty_labels}")