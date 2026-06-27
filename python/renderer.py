from PIL import Image
from PIL import ImageDraw


class HandwritingRenderer:

    def __init__(self):

        self.width = 320

        self.height = 240

    def render(self, strokes, filename):
        print("Number of strokes :", len(strokes))
        image = Image.new(

            "RGB",

            (self.width, self.height),

            "white"

        )

        draw = ImageDraw.Draw(image)

        for stroke in strokes:

            if len(stroke) < 2:

                continue

            draw.line(

                stroke,

                fill="black",

                width=3

            )

        image.save(filename)

        print()

        print("Handwriting image saved.")

        print(filename)

        print()