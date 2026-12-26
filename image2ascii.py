from PIL import Image
import numpy as np
import matplotlib as plt

x = Image.open('image.jpeg').convert("RGB")

symbols = " .:-=+*#%"

pixels = np.array(x)

square_size = 8

height, width, _ = pixels.shape

brightness_grid = []

for y in range(0, height, square_size):
    row = []
    for x in range(0, width, square_size):
        square = pixels[y:y+square_size, x:x+square_size]
        brightness = np.mean(square)
        row.append(brightness)
    brightness_grid.append(row)

brightness_grid = np.array(brightness_grid)

ascii_image = []

for r in range(0, len(brightness_grid)):
    image_row = []
    for c in range(0, len(brightness_grid[r])):
        image_pixel = brightness_grid[r][c]
        index = int(image_pixel / 256 * len(symbols))
        image_row.append(symbols[index])
    ascii_image.append(image_row)

print("\n".join("".join(row) for row in ascii_image))