from pathlib import Path
from shutil import copy2
from pycocotools.coco import COCO

# ---------------------------------------------------
# Paths
# ---------------------------------------------------

DATASET_DIR = Path("dataset/People")
ANNOTATION_FILE = DATASET_DIR / "annotations" / "instances.json"
IMAGE_DIR = DATASET_DIR / "images"

OUTPUT_DIR = Path("data")

IMAGE_OUTPUT = OUTPUT_DIR / "images"
LABEL_OUTPUT = OUTPUT_DIR / "labels"

# ---------------------------------------------------
# Create folders
# ---------------------------------------------------

IMAGE_OUTPUT.mkdir(parents=True, exist_ok=True)
LABEL_OUTPUT.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------
# Load COCO
# ---------------------------------------------------

coco = COCO(str(ANNOTATION_FILE))

print("Converting COCO dataset to YOLO Segmentation...\n")

# ---------------------------------------------------
# Process every image
# ---------------------------------------------------

image_ids = coco.getImgIds()

for image_id in image_ids:

    image = coco.loadImgs(image_id)[0]

    width = image["width"]
    height = image["height"]

    image_name = image["file_name"]

    source_image = IMAGE_DIR / image_name
    destination_image = IMAGE_OUTPUT / image_name

    copy2(source_image, destination_image)

    annotation_ids = coco.getAnnIds(imgIds=image_id)

    annotations = coco.loadAnns(annotation_ids)

    label_file = LABEL_OUTPUT / image_name.replace(".jpg", ".txt")

    with open(label_file, "w") as f:

        for ann in annotations:

            if ann["iscrowd"] == 1:
                continue

            segmentation = ann["segmentation"]

            if not isinstance(segmentation, list):
                continue

            if len(segmentation) == 0:
                continue

            polygon = segmentation[0]

            normalized = []

            for i in range(0, len(polygon), 2):

                x = polygon[i] / width
                y = polygon[i + 1] / height

                normalized.append(f"{x:.6f}")
                normalized.append(f"{y:.6f}")

            class_id = 0

            line = str(class_id) + " " + " ".join(normalized)

            f.write(line + "\n")

print("\nDone!")
print(f"Images : {len(list(IMAGE_OUTPUT.glob('*.jpg')))}")
print(f"Labels : {len(list(LABEL_OUTPUT.glob('*.txt')))}")