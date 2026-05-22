import os
import cv2
from tqdm import tqdm
DATASET_PATH = "data/raw/real-vs-fake"

corrupt = 0
total = 0

valid_extensions = ('.jpg', '.jpeg', '.png')

for root, dirs, files in os.walk(DATASET_PATH):

    for file in tqdm(files):

        if file.lower().endswith(valid_extensions):

            total += 1

            path = os.path.join(root, file)

            img = cv2.imread(path)

            if img is None:
                corrupt += 1
                print(f"Corrupt file: {path}")

print(f"\nTotal Images: {total}")
print(f"Corrupt Images: {corrupt}")