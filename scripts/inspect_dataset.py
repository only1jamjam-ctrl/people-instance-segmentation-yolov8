from pycocotools.coco import COCO
from pathlib import Path

annotation_file = Path("dataset/People/annotations/instances.json")

coco = COCO(str(annotation_file))

print("=" * 50)
print("DATASET SUMMARY")
print("=" * 50)

print(f"Images      : {len(coco.imgs)}")
print(f"Annotations : {len(coco.anns)}")
print(f"Categories  : {len(coco.cats)}")

print("\nCategories:")

for cat_id, cat in coco.cats.items():
    print(f"  {cat_id}: {cat['name']}")

print("\nFirst annotation:")

ann = next(iter(coco.anns.values()))

print(f"Annotation ID : {ann['id']}")
print(f"Image ID      : {ann['image_id']}")
print(f"Area          : {ann['area']}")
print(f"iscrowd       : {ann['iscrowd']}")

print("\nSegmentation type:")
print(type(ann["segmentation"]))

if isinstance(ann["segmentation"], list):
    print("Polygon segmentation")
    print(f"Number of polygons: {len(ann['segmentation'])}")
    print(f"First polygon has {len(ann['segmentation'][0])//2} points")
else:
    print("RLE segmentation")