# 🖼️ Image2ASCII

Convert ordinary images into ASCII art directly in your terminal using Python.

Image2ASCII processes an image, analyzes the brightness of its pixel regions, and replaces them with characters from a predefined brightness gradient (` .:-=+*#%`). The result is a text-based representation of the original image.

## ✨ Features

- 📂 Load images in RGB format.
- 🔢 Extract and process pixel data using NumPy.
- 💡 Calculate average brightness for pixel regions.
- 🔤 Map brightness values to ASCII characters.
- 🎨 Customize character gradients and region sizes.
- 🖥️ Display the generated ASCII image in the terminal.

## 🛠️ Installation

**1. Clone the repository**

```bash
git clone https://github.com/USERNAME/Image2ASCII.git
cd Image2ASCII
```

**2. Install dependencies**

```bash
pip install pillow numpy
```

**3. Add your image**

Place your image inside the project directory and name it `image.jpeg`, or change the filename in the source code.

**4. Run the project**

```bash
python main.py
```

## ⚙️ Main Code Aspects

| Component | Description |
|---|---|
| `PIL.Image` | Loads the image and converts it into RGB format. |
| `np.array()` | Converts image data into a multidimensional NumPy array. |
| `square_size` | Defines the dimensions of each pixel region (8×8 by default). |
| `np.mean()` | Calculates the average brightness of each region. |
| `symbols` | Defines the characters used for brightness mapping. |
| Character Mapping | Converts numerical brightness values into ASCII characters. |
| `join()` | Combines characters and rows into the final ASCII image. |

## 🎛️ Customization

You can modify these variables to change the output:

```python
symbols = " .:-=+*#%"
square_size = 8
```

- **Smaller `square_size`:** More image details and a larger ASCII output.
- **Larger `square_size`:** Less detail and a smaller ASCII output.
- **Different `symbols`:** Changes the visual appearance of the generated image.

## 📚 Libraries

- **Pillow** — Image loading and RGB conversion.
- **NumPy** — Pixel extraction, array manipulation, and brightness calculations.

---

⭐ Feel free to explore, experiment, and improve the project!
