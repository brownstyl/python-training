# Turning an image into pixels.
# Pillow reads image formats such as BMP, PNG, and JPEG.

# Import argparse for reading command-line arguments.
import argparse
# Import Path for safe and readable file paths.
from pathlib import Path

# Import Pillow's Image class for opening and processing images.
from PIL import Image


# Create a function that loads an image and converts it into RGB pixel data.
def load_pixels(image_path: Path) -> tuple[Image.Image, list[list[tuple[int, int, int]]]]:
    # Open the image and convert every pixel to RGB format.
    # RGB means each pixel has a red, green, and blue value.
    image = Image.open(image_path).convert("RGB")

    # Create an empty 2D grid, then fill it with each pixel's RGB value.
    # The outer list represents rows, and the inner list represents columns.
    pixels = [
        [image.getpixel((x, y)) for x in range(image.width)]
        for y in range(image.height)
    ]

    # Return both the Pillow image and the 2D pixel grid.
    return image, pixels


# Create a function that converts the pixel grid into a text preview.
def print_pixel_preview(
    pixels: list[list[tuple[int, int, int]]],
    width: int,
) -> None:
    # Calculate the original image size from the pixel grid.
    image_height = len(pixels)
    image_width = len(pixels[0])

    # Limit the preview width and calculate a shorter height for console display.
    # Dividing by 2 helps compensate for characters being taller than they are wide.
    preview_width = min(width, image_width)
    preview_height = max(1, round(preview_width * image_height / image_width / 2))

    # Create a Pillow image and copy all RGB pixels into it.
    preview = Image.new("RGB", (image_width, image_height))
    preview.putdata([pixel for row in pixels for pixel in row])

    # Resize the image so it fits inside the terminal preview.
    # BOX produces a simple, fast downscaled image.
    preview = preview.resize((preview_width, preview_height), Image.Resampling.BOX)

    # Assign each brightness level to a character.
    # Brighter pixels use the characters near the end of this string.
    characters = "@%#*+=-:. "

    # Visit each row of the small preview image.
    for y in range(preview_height):
        row = ""

        # Visit every column in the current row.
        for x in range(preview_width):
            # Read the RGB values at this preview position.
            red, green, blue = preview.getpixel((x, y))

            # Convert RGB color into one average brightness value.
            # The result is between 0 and 255.
            brightness = (red + green + blue) // 3

            # Map 0–255 brightness to an index in the characters string.
            character_index = brightness * (len(characters) - 1) // 255

            # Add the matching character to the current text row.
            row += characters[character_index]

        # Print one complete row of the ASCII preview.
        print(row)


# Define the main program that connects every step together.
def main() -> None:
    # Create an argument parser for command-line options.
    parser = argparse.ArgumentParser(description="Read an image and display its pixels.")

    # Add an optional image path argument.
    # If no path is supplied, it uses img.bmp beside this Python file.
    parser.add_argument(
        "image",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("img.bmp"),
        help="Path to a BMP, PNG, JPEG, or other Pillow-supported image",
    )

    # Add an option to control the maximum preview width.
    parser.add_argument(
        "--width",
        type=int,
        default=60,
        help="Maximum ASCII preview width",
    )

    # Add an option that opens the original image after reading it.
    parser.add_argument(
        "--show",
        action="store_true",
        help="Open the original image in the system image viewer",
    )

    # Read and process all arguments supplied by the user.
    args = parser.parse_args()

    # Convert the selected image path into an absolute path.
    image_path = args.image.resolve()

    # Load the image and turn it into rows and columns of RGB values.
    image, pixels = load_pixels(image_path)

    # Print basic information about the image.
    print(f"Image: {image_path}")
    print(f"Size: {image.width} x {image.height} pixels")

    # Print the RGB value at the top-left and center pixels.
    print(f"Pixel 0,0: RGB{pixels[0][0]}")
    print(f"Pixel at center: RGB{pixels[image.height // 2][image.width // 2]}")

    # Print the heading and text-based representation of the pixels.
    print("\nASCII preview:")
    print_pixel_preview(pixels, args.width)

    # Open the original image only when the --show option was requested.
    if args.show:
        image.show()


# Run main() only when this file is executed directly.
# It does not run if this file is imported as a module.
if __name__ == "__main__":
    main()