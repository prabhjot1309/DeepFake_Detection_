import os
import random
import cv2
import matplotlib.pyplot as plt

REAL_PATH = "data/raw/real-vs-fake/train/real"
FAKE_PATH = "data/raw/real-vs-fake/train/fake"

real_images = random.sample(os.listdir(REAL_PATH), 4)
fake_images = random.sample(os.listdir(FAKE_PATH), 4)

plt.figure(figsize=(12,6))

# REAL IMAGES
for i, img_name in enumerate(real_images):

    path = os.path.join(REAL_PATH, img_name)

    img = cv2.imread(path)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    plt.subplot(2,4,i+1)
    plt.imshow(img)
    plt.title("REAL")
    plt.axis("off")

# FAKE IMAGES
for i, img_name in enumerate(fake_images):

    path = os.path.join(FAKE_PATH, img_name)

    img = cv2.imread(path)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    plt.subplot(2,4,i+5)
    plt.imshow(img)
    plt.title("FAKE")
    plt.axis("off")

plt.tight_layout()
plt.show()