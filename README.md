# 🖼️ Image2ASCII

> ✨ Transform ordinary images into ASCII art using Python!

**Image2ASCII** is a Python project that converts digital images into ASCII art through pixel brightness analysis and character mapping.

It transforms an image into a grid of text characters, where each character represents the average brightness of a specific region of the original image.

Using a gradient of 9 characters (` .:-=+*#%`), the program recreates the visual structure of an image directly in the terminal. Darker areas are represented by denser characters, while brighter areas use lighter characters.

## ⚙️ How It Works

The conversion process consists of 6 steps:

1. 📂 **Image Loading** — Pillow loads the original image and converts it into RGB format.

2. 🔢 **Pixel Extraction** — NumPy converts image data into a multidimensional array, making pixel values accessible for processing.

3. ✂️ **Image Segmentation** — The image is divided into smaller 8×8 pixel regions using the `square_size` parameter.

4. 💡 **Brightness Calculation** — NumPy's `mean()` function calculates the average brightness of each region. These values are stored in a 2D brightness grid.

5. 🔤 **Character Mapping** — Each brightness value is mapped to one of the 9 characters in the ASCII gradient. Darker regions receive denser characters, while brighter regions receive lighter ones.

6. 🖥️ **ASCII Rendering** — The generated characters are organized into rows and printed in the terminal, reconstructing the original image using text.

## 📚 Libraries Used

| Library | Purpose |
|---|---|
| **Pillow (PIL)** 🖼️ | Loading images and converting them into RGB format. |
| **NumPy** 🔢 | Converting image data into arrays, extracting pixel regions, and calculating average brightness. |
| **Matplotlib** 📊 | Imported for potential future visualization, but not currently used. |

## 🛠️ Technologies & Concepts

- 🐍 Python
- 🖼️ Image Processing
- 🔢 NumPy Arrays
- 🎨 Pixel Manipulation
- 💡 Brightness Analysis
- 🔤 ASCII Character Mapping
- ✂️ Image Segmentation
- ➗ Mathematical Operations

## 🎛️ Configuration

You can customize the conversion using two main parameters:

- `square_size = 8` — Controls the size of each pixel region. Smaller values preserve more image details, while larger values create a more simplified result.
- `symbols = " .:-=+*#%"` — Defines the 9-character brightness gradient used to recreate the image.

## 🎯 Project Goal

I built this project to explore the fundamentals of image processing and understand how digital images can be represented through numerical data.

Instead of relying on an existing image-to-ASCII conversion library, I implemented the conversion algorithm myself — from loading images and extracting pixel data to calculating brightness, mapping characters, and rendering the final result in the terminal.

**The goal was simple: understand how an image can be transformed into something entirely different using just pixels, mathematics, and characters.** 🚀

---

⭐ If you find this project interesting, feel free to explore the code!
