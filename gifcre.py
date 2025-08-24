import sys
import numpy as np
import imageio.v3 as iio
import tkinter as tk
from tkinter import filedialog
from PIL import Image

def load_and_normalize(fp, target_size=None, bg=(255, 255, 255)):
    
    im = Image.open(fp).convert("RGBA")  

    
    if target_size is not None:
        im = im.resize(target_size, Image.LANCZOS)

   
    if im.mode == "RGBA":
        bg_img = Image.new("RGB", im.size, bg)
        alpha = im.getchannel("A")
        im_rgb = Image.composite(im.convert("RGB"), bg_img, alpha)
    else:
        im_rgb = im.convert("RGB")

    return np.array(im_rgb, dtype=np.uint8)


root = tk.Tk()
root.withdraw()

filenames = filedialog.askopenfilenames(
    title="Select 2 Images",
    
    filetypes=[("Image Files", "*.png *.jpg *.jpeg *.gif *.bmp *.webp")]
)
filenames = list(filenames)

if len(filenames) != 2:
    print("Please select exactly 2 images.")
    sys.exit(1)

print("Selected images:", filenames)


with Image.open(filenames[0]) as im0:
    base_size = im0.size  

img0 = load_and_normalize(filenames[0], target_size=base_size)
img1 = load_and_normalize(filenames[1], target_size=base_size)

images = [img0, img1]


iio.imwrite("hurray.gif", images, duration=500, loop=0)
print("Saved animated GIF -> hurray.gif")
