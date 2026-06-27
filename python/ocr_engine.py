import easyocr


class OCREngine:

    def __init__(self):

        self.reader = easyocr.Reader(

            ['en'],

            gpu=False
        )

    def recognize(self, image_path):

        result = self.reader.readtext(

            image_path,

            detail=0
        )

        text = " ".join(result)

        return text