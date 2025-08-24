# Image to GIF Converter

This small Python tool lets a user select **two images** from their
computer and automatically combines them into an **animated GIF**
(`hurray.gif`).

------------------------------------------------------------------------

## ✨ Features

-   Select images via a native **file dialog** (no need to type paths).
-   Supports **PNG, JPG, JPEG, GIF, BMP, and WebP** formats.
-   Handles transparency (PNG/WebP) by compositing onto a white
    background.
-   Automatically **resizes the second image** to match the first, so
    the GIF always works.
-   Saves the output as `hurray.gif` in the current working directory.

------------------------------------------------------------------------

## 🛠 Requirements

-   Python 3.7+
-   The following Python libraries:
    -   `imageio` (for reading/writing GIFs)
    -   `Pillow` (for resizing and transparency handling)
    -   `tkinter` (usually comes with Python by default)

Install dependencies with:

``` bash
pip install imageio pillow
```

------------------------------------------------------------------------

## ▶️ Usage

1.  Clone or download this project.\
2.  Run the script:

``` bash
python gif_maker.py
```

3.  A file picker will open --- select exactly **two images**.\
4.  The script will create a file called:

```{=html}
<!-- -->
```
    hurray.gif

in the same folder.

------------------------------------------------------------------------

## ⚠️ Notes

-   If you don't pick **exactly two images**, the script will exit with
    a warning.\
-   Both images are resized to match the first image's dimensions.\
-   Default background for transparent images is **white**, but you can
    change it in the code (`bg=(255, 255, 255)`).

------------------------------------------------------------------------

## 📸 Example

Input: - `photo1.png` - `photo2.jpg`

Output: - `hurray.gif` → An animated GIF that alternates between
`photo1` and `photo2` every **500 ms**.

------------------------------------------------------------------------

## 🚀 Future Ideas

-   Add support for more than 2 images.\
-   Let the user set the frame duration.\
-   Option for transparent GIF backgrounds.

------------------------------------------------------------------------
