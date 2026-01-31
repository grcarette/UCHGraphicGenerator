from PIL import Image, ImageDraw, ImageFont
from image_processor import ImageProcessor

from constants import *

class GraphicGenerator:
    def __init__(self):
        pass

    def generate_graphic(self, player_data, tournament_data):
        background = "crumblebridge"
        base_image = self.load_background(background)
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

    def load_background(self, background="default_bg"):
        background_path = f"assets/backgrounds/{background}.png"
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
            CHAR_SCALE = 0.6

            for i, player in enumerate(player_data):
                player_character = player.get("character")
                character_image = self.load_character(player_character)

                if character_image is None:
                    continue

                # 1. Scale the character
                orig_w, orig_h = character_image.size
                new_w = int(orig_w * CHAR_SCALE)
                new_h = int(orig_h * CHAR_SCALE)
                character_image = character_image.resize((new_w, new_h), Image.Resampling.LANCZOS)
                
                # 2. Get box info
                box_x, box_y = ORIGINS[i]
                box_w, box_h = BOX_SIZE

                # 3. Horizontal Center + Vertical Bottom Anchor
                # Center X: Standard math
                offset_x = (box_w - new_w) // 2
                
                # Anchor Y: Push the image down to the very bottom of the box
                # If the character is 400px tall and the box is 500px, 
                # this starts the paste at 100px down from the top.
                offset_y = box_h - new_h

                # 4. Paste
                image.paste(character_image, (box_x + offset_x, box_y + offset_y), character_image)

                # 5. Overlays
                image = self.add_player_text(image, player['name'], i)
                image = self.add_placement_text(image, player['placement'], i)

            return image

    def add_player_text(self, image, player_name, player_number):
            box_x, box_y = ORIGINS[player_number]
            main_box_w, main_box_h = BOX_SIZE
            txt_box_w, txt_box_h = TEXTBOX_SIZE

            target_x = box_x
            target_y = box_y + main_box_h + TEXTBOX_OFFSET

            draw = ImageDraw.Draw(image)
            font_size = 32 
            font = ImageFont.truetype(FONT_PATH, font_size)
            stroke_w = 3

            while draw.textbbox((0, 0), player_name, font=font, stroke_width=stroke_w)[2] > txt_box_w:
                font_size -= 1
                font = ImageFont.truetype(FONT_PATH, font_size)

            bbox = draw.textbbox((0, 0), player_name, font=font, stroke_width=stroke_w)
            
            text_w = bbox[2] - bbox[0]
            text_h = bbox[3] - bbox[1]

            final_x = target_x + (txt_box_w - text_w) // 2 - bbox[0]
            final_y = target_y + (txt_box_h - text_h) // 2 - bbox[1]

            draw.text(
                (final_x, final_y), 
                player_name, 
                font=font, 
                fill="white", 
                stroke_width=stroke_w, 
                stroke_fill="black"
            )

            return image

    def add_placement_text(self, image, placement, box_number):
            # 1. Get the box origin
            box_x, box_y = ORIGINS[box_number]
            
            # 2. Set up colors and padding
            # 242424 in hex is a very dark charcoal/off-black
            placement_color = "#242424"
            padding = 10 
            
            # 3. Load font
            # Note: Ideally, use a path to an italic ttf (e.g., 'font-italic.ttf')
            font_size = 64 
            font = ImageFont.truetype(FONT_PATH, font_size)

            draw = ImageDraw.Draw(image)

            # 4. Calculate position
            # We place it at the origin + padding
            text_x = box_x + padding
            text_y = box_y + padding

            # 5. Draw the number
            # Convert placement (int) to string
            draw.text(
                (text_x, text_y), 
                str(placement), 
                font=font, 
                fill=placement_color
            )

            return image

    def load_character(self, character_name, pose="Victory.002"):
        try:
            character_image = Image.open(f"assets/characters/{character_name}/{character_name}_{pose}.png")
            return character_image
        except IOError as e:
            print(f"Error loading character image for {character_name}: {e}")
            return None

    def add_title(self, image, title):
            X1, Y1, X2, Y2 = 300, 50, 1100, 200
            box_w = X2 - X1
            box_h = Y2 - Y1
            
            stroke_w = 3
            font_size = 96
            font = ImageFont.truetype(FONT_PATH, font_size)

            draw = ImageDraw.Draw(image)

            text_bbox = draw.textbbox((0, 0), title, font=font, stroke_width=stroke_w)
            text_w = text_bbox[2] - text_bbox[0]
            text_h = text_bbox[3] - text_bbox[1]

            text_x = X1 + (box_w - text_w) // 2
            text_y = Y1 + (box_h - text_h) // 2

            draw.text(
                (text_x, text_y), 
                title, 
                font=font, 
                fill="white", 
                stroke_width=stroke_w, 
                stroke_fill="black"
            )

            return image

if __name__ == "__main__":
    generator = GraphicGenerator()
    sample_data = [
        {'name': 'Morfin', 'placement': 1, 'character': 'Horse'},
        {'name': 'Raito', 'placement': 2, 'character': 'Bunny'},
        {'name': 'Sanwuchito du jamon', 'placement': 3, 'character': 'Chicken'},
        {'name': 'RSQ', 'placement': 4, 'character': 'Chameleon'},
        {'name': 'Coldheart', 'placement': 5, 'character': 'Raccoon'},
        {'name': 'Bojack', 'placement': 6, 'character': 'Horse'},
        {'name': 'Damu', 'placement': 7, 'character': 'Squirrel'},
        {'name': 'Milena', 'placement': 8, 'character': 'Chicken'},
    ]
    sample_tournament_data = {'title': 'test tournament'}
    generator.generate_graphic(sample_data, sample_tournament_data)