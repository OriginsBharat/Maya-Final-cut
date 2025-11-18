from PIL import Image, ImageDraw, ImageFont
import os

def create_sample_image(filename, size=(1280, 720)):
    """Creates a sample image with a simple gradient for a 16:9 thumbnail."""
    print(f"Generating sample image: {filename}...")
    image = Image.new("RGB", size)
    draw = ImageDraw.Draw(image)

    # A more visually appealing gradient
    for i in range(size[1]):
        ratio = i / size[1]
        # Blue to a darker, slightly purple-ish blue
        color = (int(20 * (1 - ratio) + 40 * ratio),
                 int(30 * (1 - ratio) + 20 * ratio),
                 int(80 * (1 - ratio) + 100 * ratio))
        draw.line([(0, i), (size[0], i)], fill=color)

    image.save(filename, "PNG")
    print("Sample image created.")

def create_thumbnail_level2(image_path, text, output_path, font_size=100):
    """
    Creates a 'Level 2' thumbnail with a better font, stroke, and drop shadow.

    Args:
        image_path (str): Path to the base image file.
        text (str): The text to overlay on the image.
        output_path (str): The path where the thumbnail will be saved.
        font_size (int, optional): The size of the font. Defaults to 100.
    """
    try:
        print(f"\nOpening base image: {image_path}")
        base_image = Image.open(image_path).convert("RGBA")

        # --- Use a standard, high-quality system font ---
        font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
        if os.path.exists(font_path):
            font = ImageFont.truetype(font_path, font_size)
            print(f"Using font: {font_path}")
        else:
            print("Default font not found, using basic PIL font.")
            font = ImageFont.load_default()

        # --- Create layers for text, stroke, and shadow ---
        text_layer = Image.new("RGBA", base_image.size, (255, 255, 255, 0))
        shadow_layer = Image.new("RGBA", base_image.size, (255, 255, 255, 0))

        draw_text = ImageDraw.Draw(text_layer)
        draw_shadow = ImageDraw.Draw(shadow_layer)

        # --- Calculate text position ---
        lines = text.split('\\n')
        image_width, image_height = base_image.size

        # Calculate total height of the text block for vertical centering
        line_heights = [draw_text.textbbox((0,0), line, font=font)[3] - draw_text.textbbox((0,0), line, font=font)[1] for line in lines]
        total_text_height = sum(line_heights)
        current_y = (image_height - total_text_height) / 2

        # --- Draw each line of text with shadow and stroke ---
        for i, line in enumerate(lines):
            text_bbox = draw_text.textbbox((0, 0), line, font=font)
            text_width = text_bbox[2] - text_bbox[0]
            x = (image_width - text_width) / 2

            # 1. Draw the drop shadow (dark gray, offset)
            shadow_offset = 8
            draw_shadow.text((x + shadow_offset, current_y + shadow_offset), line, font=font, fill=(0, 0, 0, 128)) # Semi-transparent black

            # 2. Draw the text stroke (thicker, black)
            stroke_width = 5
            for dx in range(-stroke_width, stroke_width + 1):
                for dy in range(-stroke_width, stroke_width + 1):
                    if dx*dx + dy*dy <= stroke_width*stroke_width:
                         draw_text.text((x + dx, current_y + dy), line, font=font, fill="black")

            # 3. Draw the main text (yellow)
            draw_text.text((x, current_y), line, font=font, fill="yellow")

            current_y += line_heights[i]

        print(f"Drawing text with effects: '{text}'")

        # --- Composite the layers ---
        # Start with the base image
        out = Image.alpha_composite(base_image, shadow_layer)
        # Add the text and its stroke on top
        out = Image.alpha_composite(out, text_layer)

        print(f"Saving 'Level 2' thumbnail to {output_path}")
        out.convert("RGB").save(output_path, "PNG")
        print("Thumbnail creation complete.")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == '__main__':
    sample_image_dir = "maya/data/sample_images"
    output_dir = "maya/data"

    base_image_path = os.path.join(sample_image_dir, "sample_background_L2.png")
    output_image_path = os.path.join(output_dir, "generated_thumbnail_L2.png")

    # 1. Create a 16:9 sample image for a standard video thumbnail
    create_sample_image(base_image_path, size=(1280, 720))

    # 2. Create the thumbnail with the new, improved styling
    thumbnail_text = "MAYA IS ALIVE!\\nLEVEL 2 THUMBNAIL"
    create_thumbnail_level2(base_image_path, thumbnail_text, output_image_path)

    print(f"\n✅ Example complete. Upgraded thumbnail saved to {output_image_path}")
