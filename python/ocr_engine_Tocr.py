from PIL import Image
import torch

from transformers import (
    TrOCRProcessor,
    VisionEncoderDecoderModel,
)


class OCREngine:

    def __init__(self):

        print("\nLoading Microsoft TrOCR...")

        self.device = (
            "cuda"
            if torch.cuda.is_available()
            else "cpu"
        )

        self.processor = TrOCRProcessor.from_pretrained(
            "microsoft/trocr-base-handwritten"
        )

        self.model = VisionEncoderDecoderModel.from_pretrained(
            "microsoft/trocr-base-handwritten"
        )

        self.model.to(self.device)

        print(f"TrOCR Loaded ({self.device.upper()})\n")

    def recognize(self, image_path):

        image = Image.open(image_path).convert("RGB")

        pixel_values = self.processor(
            images=image,
            return_tensors="pt"
        ).pixel_values

        pixel_values = pixel_values.to(self.device)

        generated_ids = self.model.generate(
            pixel_values
        )

        text = self.processor.batch_decode(
            generated_ids,
            skip_special_tokens=True
        )[0]

        return text.strip()