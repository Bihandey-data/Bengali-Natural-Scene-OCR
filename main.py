
from pathlib import Path

# Locate our training annotation file
annotation_file = Path("dataset/train/train_gt.txt")

# Read the file
with open(annotation_file, "r", encoding="utf-8") as file:
    lines = file.readlines()

print("BENGALI OCR PROJECT")
print("-------------------")

print("Total annotation lines:", len(lines))

print("\nFirst 5 image labels:\n")

for line in lines[:5]:
    parts = line.strip().split(maxsplit=1)

    if len(parts) == 2:
        image_name, bengali_text = parts
        print("Image:", image_name)
        print("Bengali text:", bengali_text)
        print("-------------------")


import os

# Get the first image name
first_line = lines[0].strip()
image_name, bengali_text = first_line.split(maxsplit=1)

# Find the image
image_path = os.path.join(
    "dataset", "train", image_name
)

print("Opening Bengali image...")
print("Correct Bengali text:", bengali_text)

# Open the image
os.startfile(image_path)


import cv2
import matplotlib.pyplot as plt

# Load the first Bengali image
image = cv2.imread(image_path)

# Check whether image loaded successfully
if image is None:
    print("Image not found!")
else:
    # Convert image into grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Apply thresholding
    _, threshold = cv2.threshold(
        gray, 127, 255, cv2.THRESH_BINARY
    )

    # Display all three images
    plt.figure(figsize=(12, 5))

    plt.subplot(1, 3, 1)
    plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    plt.title("Original Image")
    plt.axis("off")

    plt.subplot(1, 3, 2)
    plt.imshow(gray, cmap="gray")
    plt.title("Grayscale Image")
    plt.axis("off")

    plt.subplot(1, 3, 3)
    plt.imshow(threshold, cmap="gray")
    plt.title("Threshold Image")
    plt.axis("off")

    plt.tight_layout()
    plt.show()



from pathlib import Path
import cv2
import matplotlib.pyplot as plt
import os

# ---------------------------------
# STEP 1: Load the training labels
# ---------------------------------

annotation_file = Path("dataset/train/train_gt.txt")

with open(annotation_file, "r", encoding="utf-8") as file:
    lines = file.readlines()

print("BENGALI OCR PROJECT")
print("-------------------")

print("Total annotation lines:", len(lines))

print("\nFirst 5 Bengali labels:\n")

for line in lines[:5]:
    parts = line.strip().split(maxsplit=1)

    if len(parts) == 2:
        image_name, bengali_text = parts
        print("Image:", image_name)
        print("Bengali text:", bengali_text)
        print("-------------------")


# ---------------------------------
# STEP 2: Select the first image
# ---------------------------------

if len(lines) == 0:
    print("No annotation data found!")

else:
    first_line = lines[0].strip()
    image_name, bengali_text = first_line.split(maxsplit=1)

    image_path = os.path.join(
        "dataset",
        "train",
        image_name
    )

    print("\nOpening Bengali image...")
    print("Correct Bengali text:", bengali_text)


    # ---------------------------------
    # STEP 3: Read the image
    # ---------------------------------

    image = cv2.imread(image_path)

    if image is None:
        print("Image not found! Check the image path.")

    else:

        # ---------------------------------
        # STEP 4: Convert to grayscale
        # ---------------------------------

        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY
        )


        # ---------------------------------
        # STEP 5: Global thresholding
        # ---------------------------------

        _, threshold = cv2.threshold(
            gray,
            127,
            255,
            cv2.THRESH_BINARY
        )


        # ---------------------------------
        # STEP 6: Adaptive thresholding
        # ---------------------------------

        adaptive = cv2.adaptiveThreshold(
            gray,
            255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY,
            11,
            2
        )


        # ---------------------------------
        # STEP 7: Display all images
        # ---------------------------------

        plt.figure(figsize=(14, 5))

        plt.subplot(1, 4, 1)
        plt.imshow(
            cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        )
        plt.title("Original Image")
        plt.axis("off")

        plt.subplot(1, 4, 2)
        plt.imshow(gray, cmap="gray")
        plt.title("Grayscale Image")
        plt.axis("off")

        plt.subplot(1, 4, 3)
        plt.imshow(threshold, cmap="gray")
        plt.title("Global Threshold")
        plt.axis("off")

        plt.subplot(1, 4, 4)
        plt.imshow(adaptive, cmap="gray")
        plt.title("Adaptive Threshold")
        plt.axis("off")

        plt.tight_layout()
        plt.show()



from pathlib import Path
import cv2
import matplotlib.pyplot as plt
import os

# =====================================
# STEP 1: LOAD BENGALI DATASET LABELS
# =====================================

annotation_file = Path("dataset/train/train_gt.txt")

with open(annotation_file, "r", encoding="utf-8") as file:
    lines = file.readlines()

print("BENGALI OCR PROJECT")
print("===================")

print("Total annotation lines:", len(lines))

print("\nFirst 5 Bengali labels:\n")

for line in lines[:5]:
    parts = line.strip().split(maxsplit=1)

    if len(parts) == 2:
        image_name, bengali_text = parts
        print("Image:", image_name)
        print("Bengali text:", bengali_text)
        print("-------------------")


# =====================================
# STEP 2: SELECT FIRST IMAGE
# =====================================

if len(lines) == 0:
    print("No annotation data found!")

else:
    first_line = lines[0].strip()
    image_name, bengali_text = first_line.split(maxsplit=1)

    image_path = os.path.join(
        "dataset",
        "train",
        image_name
    )

    print("\nCorrect Bengali text:", bengali_text)


    # =====================================
    # STEP 3: LOAD IMAGE
    # =====================================

    image = cv2.imread(image_path)

    if image is None:
        print("Image not found! Check the image path.")

    else:

        # =====================================
        # STEP 4: CONVERT TO GRAYSCALE
        # =====================================

        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY
        )


        # =====================================
        # STEP 5: REMOVE IMAGE NOISE
        # =====================================

        denoised = cv2.medianBlur(gray, 3)


        # =====================================
        # STEP 6: GLOBAL THRESHOLDING
        # =====================================

        _, threshold = cv2.threshold(
            gray,
            127,
            255,
            cv2.THRESH_BINARY
        )


        # =====================================
        # STEP 7: ADAPTIVE THRESHOLDING
        # =====================================

        adaptive = cv2.adaptiveThreshold(
            denoised,
            255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY,
            11,
            2
        )


        # =====================================
        # STEP 8: DISPLAY ALL FIVE IMAGES
        # =====================================

        plt.figure(figsize=(16, 5))

        # Original image
        plt.subplot(1, 5, 1)
        plt.imshow(
            cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        )
        plt.title("Original Image")
        plt.axis("off")

        # Grayscale image
        plt.subplot(1, 5, 2)
        plt.imshow(gray, cmap="gray")
        plt.title("Grayscale")
        plt.axis("off")

        # Denoised image
        plt.subplot(1, 5, 3)
        plt.imshow(denoised, cmap="gray")
        plt.title("Denoised")
        plt.axis("off")

        # Global threshold
        plt.subplot(1, 5, 4)
        plt.imshow(threshold, cmap="gray")
        plt.title("Global Threshold")
        plt.axis("off")

        # Adaptive threshold
        plt.subplot(1, 5, 5)
        plt.imshow(adaptive, cmap="gray")
        plt.title("Adaptive Threshold")
        plt.axis("off")

        plt.tight_layout()
        plt.show()

        print("\nImage preprocessing completed successfully!")
