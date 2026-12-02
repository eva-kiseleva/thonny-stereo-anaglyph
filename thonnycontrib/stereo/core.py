from PIL import Image


def create_anaglyph(left_path, right_path):
    with Image.open(left_path, formats=["PNG"]) as left, Image.open(right_path, formats=["PNG"]) as right:
        if left.size != right.size:
            raise ValueError("Ширина и высота двух кадров должны совпадать.")
        def rgb(frame):
            rgba = frame.convert("RGBA")
            background = Image.new("RGB", frame.size, "white")
            background.paste(rgba, mask=rgba.getchannel("A"))
            return background

        left_rgb, right_rgb = rgb(left), rgb(right)
        return Image.merge("RGB", (left_rgb.getchannel("R"),
                                   right_rgb.getchannel("G"), right_rgb.getchannel("B")))
