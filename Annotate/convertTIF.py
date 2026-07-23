import cv2
from PIL import Image

# Read the TIFF image
img = cv2.imread('image.tif', cv2.IMREAD_UNCHANGED)

# Convert to RGB if the image is grayscale
if len(img.shape) == 2:
    img = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)

# Convert the image using PIL
pil_img = Image.fromarray(img)
pil_img.save('image.png')