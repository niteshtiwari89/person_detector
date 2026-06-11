import cv2
import torch
import numpy as np
from torchvision import transforms

from app.crowd.csrnet import CSRNet


class CrowdPredictor:

    def __init__(self):

        self.device = (
            "cuda"
            if torch.cuda.is_available()
            else "cpu"
        )

        self.model = CSRNet()

        weights = torch.load(
            "app/crowd/weights/csrnet.pth",
            map_location=self.device
        )

        self.model.load_state_dict(
            weights
        )

        self.model.to(self.device)

        self.model.eval()

        self.transform = transforms.Compose([
            transforms.ToTensor(),
            transforms.Normalize(
                mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225]
            )
        ])

    @torch.no_grad()
    def predict(self, image):

        # Handle PIL Image
        if hasattr(image, "convert"):
            image = image.convert("RGB")

        tensor = self.transform(image).unsqueeze(0)

        tensor = tensor.to(self.device)

        density_map = self.model(tensor)

        count = density_map.sum().item()

        return int(count)