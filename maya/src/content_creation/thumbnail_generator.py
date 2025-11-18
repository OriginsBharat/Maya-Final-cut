from PIL import Image, ImageDraw, ImageFont
import os
import numpy as np

def create_sample_image(filename, size=(800, 600)):
    """Creates a simple sample image with a gradient."""
    print(f"Generating sample image: {filename}...")
    image = Image.new("RGB", size)
    draw = ImageDraw.Draw(image)

    # Create a simple blue-to-black gradient for the background
    for i in range(size[1]):
        ratio = i / size[1]
        color = (int(50 * ratio), int(70 * ratio), int(120 * ratio))
        draw.line([(0, i), (size[0], i)], fill=color)

    image.save(filename, "PNG")
    print("Sample image created.")

def create_thumbnail(image_path, text, output_path, font_size=70):
    """
    Creates a thumbnail by overlaying text on a base image.

    Args:
        image_path (str): Path to the base image file.
        text (str): The text to overlay on the image.
        output_path (str): The path where the thumbnail will be saved.
        font_size (int, optional): The size of the font. Defaults to 70.
    """
    try:
        print(f"\nOpening base image: {image_path}")
        base_image = Image.open(image_path).convert("RGBA")
        txt_layer = Image.new("RGBA", base_image.size, (255, 255, 255, 0))

        # Use a common, often pre-installed font, with a fallback.
        font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
        if os.path.exists(font_path):
            font = ImageFont.truetype(font_path, font_size)
        else:
            print("Default font not found, using basic PIL font.")
            font = ImageFont.load_default()

        draw = ImageDraw.Draw(txt_layer)

        # --- Text Drawing with Stroke ---
        lines = text.split('\\n')
        image_width, image_height = base_image.size
        total_text_height = sum(draw.textbbox((0,0), line, font=font)[3] - draw.textbbox((0,0), line, font=font)[1] for line in lines)

        current_y = (image_height - total_text_height) / 2

        for line in lines:
            text_bbox = draw.textbbox((0, 0), line, font=font)
            text_width = text_bbox[2] - text_bbox[0]
            text_height = text_bbox[3] - text_bbox[1]
            x = (image_width - text_width) / 2

            # Black stroke for visibility
            stroke_width = 3
            for i in range(-stroke_width, stroke_width + 1):
                for j in range(-stroke_width, stroke_width + 1):
                    draw.text((x + i, current_y + j), line, font=font, fill="black")

            draw.text((x, current_y), line, font=font, fill="yellow")
            current_y += text_height

        print(f"Drawing text: '{text}'")
        out = Image.alpha_composite(base_image, txt_layer)

        print(f"Saving thumbnail to {output_path}")
        out.convert("RGB").save(output_path, "PNG")
        print("Thumbnail creation complete.")

    except FileNotFoundError:
        print(f"Error: The image file was not found at {image_path}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == '__main__':
    # --- Runnable Example ---
    # This script generates its own sample image, creates a thumbnail,
    # and saves the output.

    sample_image_dir = "maya/data/sample_images"
    output_dir = "maya/data"

    base_image_path = os.path.join(sample_image_dir, "sample_background.png")
    output_image_path = os.path.join(output_dir, "generated_thumbnail.png")

    # 1. Create the sample image
    create_sample_image(base_image_path)

    # 2. Create the thumbnail
    thumbnail_text = "MAYA IS ALIVE!\\nTHE VTUBER REVOLUTION"
    create_thumbnail(base_image_path, thumbnail_text, output_image_path)

    print(f"\n✅ Example complete. Thumbnail saved to {output_image_path}")
    print("You can now view this file to verify the result.")
