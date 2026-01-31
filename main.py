from PIL import Image, ImageDraw, ImageFont
from image_processor import ImageProcessor

class GraphicGenerator:
    def __init__(self):
        pass

    def generate_graphic(self, data):
        base_image = self.load_background()
        self.save_image(base_image)
        # Load background image
        # Add background color to each box
        # Stamp graph onto background
        # Stamp overlay onto background
        # For player in data
        #    Create player card
        #    Add player text
        #    Add placement text

    def load_background(self, background_path="assets/backgrounds/default_bg.png"):
        try:
            background = Image.open(background_path)
            print(f"Loaded background image from: {background_path}")
            return background
        except IOError as e:
            print(f"Error loading background image: {e}")
            return None

    def save_image(self, image, output_path="output/graphic.png"):
        try:
            image.save(output_path)
            print(f"Saved graphic to: {output_path}")
        except IOError as e:
            print(f"Error saving graphic: {e}")

if __name__ == "__main__":
    generator = GraphicGenerator()
    sample_data = {"players": ["Alice", "Bob", "Charlie"]}
    generator.generate_graphic(sample_data)