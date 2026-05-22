import os
import cv2
from tqdm import tqdm

INPUT_PATH = "data/raw/real-vs-fake"
OUTPUT_PATH = "data/processed"

IMG_SIZE = 224

splits = ["train", "valid", "test"]
classes = ["real", "fake"]

for split in splits:

    for cls in classes:

        input_dir = os.path.join(INPUT_PATH, split, cls)
        output_dir = os.path.join(OUTPUT_PATH, split, cls)

        os.makedirs(output_dir, exist_ok=True)

        images = os.listdir(input_dir)

        print(f"\nProcessing {split}/{cls}...")

        for img_name in tqdm(images):

            input_path = os.path.join(input_dir, img_name)
            output_path = os.path.join(output_dir, img_name)

            img = cv2.imread(input_path)

            if img is None:
                continue

            img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

            # Resize
            img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))

            # Save
            img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)

            cv2.imwrite(output_path, img)

print("\nPreprocessing Complete.")
