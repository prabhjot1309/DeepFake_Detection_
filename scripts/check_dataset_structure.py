import os

DATASET_PATH = "data/raw/real-vs-fake"

for split in ["train", "valid", "test"]:

    split_path = os.path.join(DATASET_PATH, split)

    print(f"\n--- {split.upper()} ---")

    if os.path.exists(split_path):

        classes = os.listdir(split_path)

        for cls in classes:

            class_path = os.path.join(split_path, cls)

            if os.path.isdir(class_path):

                count = len(os.listdir(class_path))

                print(f"{cls}: {count} images")