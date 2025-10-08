import os
from PIL import Image
import sys

def convert_images_to_jpeg(image_paths):
    """
    Converts a list of images to JPEG format.

    Args:
        image_paths (list): A list of paths to the image files.
    """
    for image_path in image_paths:
        if not os.path.exists(image_path):
            print(f"Error: File not found at {image_path}")
            continue

        try:
            img = Image.open(image_path)
            # Convert to RGB if it's not, as JPEG doesn't support alpha channels (like in PNG)
            if img.mode in ("RGBA", "P"):
                img = img.convert("RGB")

            base_name = os.path.splitext(image_path)[0]
            jpeg_path = base_name + ".jpeg"

            img.save(jpeg_path, "JPEG")
            print(f"Successfully converted {image_path} to {jpeg_path}")
        except Exception as e:
            print(f"Error converting {image_path}: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python image_converter.py <image1> <image2> ...")
        sys.exit(1)

    image_files = sys.argv[1:]
    convert_images_to_jpeg(image_files)