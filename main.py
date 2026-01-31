from PIL import Image, ImageDraw, ImageFont
from image_processor import ImageProcessor

from constants import *

class GraphicGenerator:
    def __init__(self):
        pass

    def generate_graphic(self, player_data, tournament_data):
        base_image = self.load_background()
        image = self.add_box_backgrounds(base_image)
        image = self.add_graph(image)
        image = self.add_overlay(image)
        image = self.add_players(image, player_data)
        image = self.add_title(image, tournament_data['title'])
        self.save_image(image)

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

    def add_box_backgrounds(self, base_image, box_color=BOX_DEFAULT_COLOR):
        if base_image is None:
            print("Base image is None, cannot add box background.")
            return
        for box in ORIGINS:
            box_x, box_y = box
            box_width, box_height = BOX_SIZE
            draw = ImageDraw.Draw(base_image)
            draw.rectangle([box_x, box_y, box_x + box_width, box_y + box_height], fill=box_color)
            print(f"Added box background at ({box_x}, {box_y}) with size ({box_width}, {box_height})")
        return base_image
    
    def add_graph(self, base_image):
        try:
            graph_img = Image.open(GRAPH_PATH)
        except IOError as e:
            print(f"Error loading graph image: {e}")
            return base_image

        base_image.paste(graph_img, (0, 0), graph_img)
        return base_image

    def add_overlay(self, base_image):
        try:
            overlay_img = Image.open(OVERLAY_PATH)
        except IOError as e:
            print(f"Error loading overlay image: {e}")
            return base_image

        base_image.paste(overlay_img, (0, 0), overlay_img)
        return base_image

    def save_image(self, image, output_path="output/graphic.png"):
        try:
            image.save(output_path)
            print(f"Saved graphic to: {output_path}")
        except IOError as e:
            print(f"Error saving graphic: {e}")

    def add_players(self, image, player_data):
            for i, player in enumerate(player_data):
                player_character = player.get("character")
                character_image = self.load_character(player_character)

                if character_image is None:
                    continue

                box_x, box_y = ORIGINS[i]
                
                box_w, box_h = BOX_SIZE
                char_w, char_h = character_image.size

                offset_x = (box_w - char_w) // 2
                offset_y = (box_h - char_h) // 2

                image.paste(character_image, (box_x + offset_x, box_y + offset_y), character_image)

            return image

    def load_character(self, character_name):
        pose = "Victory.002"
        try:
            character_image = Image.open(f"assets/characters/{character_name}/{character_name}_{pose}.png")
            return character_image
        except IOError as e:
            print(f"Error loading character image for {character_name}: {e}")
            return None

if __name__ == "__main__":
    generator = GraphicGenerator()
    sample_data = [{'name': 'Morfin', 'placement': 1, 'character': 'Horse'}]
    sample_tournament_data = {'name': 'test tournament'}
    generator.generate_graphic(sample_data, sample_tournament_data)