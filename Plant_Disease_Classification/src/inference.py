import torch
import torch.nn as nn

from pathlib import Path
from torchvision.models import resnet18
from torchvision import transforms
from PIL import Image


BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "resnet18_finetuned.pth"

CLASS_NAMES = [
    "Tomato Bacterial Spot",
    "Tomato Early Blight",
    "Tomato Late Blight",
    "Tomato Leaf Mold",
    "Tomato Septoria Leaf Spot",
    "Tomato Healthy"
]

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


def load_model():

    model = resnet18(weights=None)

    model.fc = nn.Linear(512, 6)

    model.load_state_dict(
        torch.load(
            MODEL_PATH,
            map_location="cpu",
            weights_only=True
        )
    )

    model.eval()

    return model


def preprocess_image(image):

    image = image.convert("RGB")

    image = transform(image)

    image = image.unsqueeze(0)

    return image

def predict_image(model, image):

    input_tensor = preprocess_image(image)

    with torch.no_grad():

        outputs = model(input_tensor)

        probabilities = torch.softmax(outputs, dim=1)

        confidence, predicted_class = torch.max(
            probabilities, dim=1
        )

    disease_name = CLASS_NAMES[predicted_class.item()]

    confidence_score = confidence.item() * 100

    return disease_name, confidence_score


if __name__ == "__main__":

    model = load_model()

    image = Image.open(BASE_DIR / "test_leaf.jpg")

    disease, confidence = predict_image(model, image)

    print(f"Predicted Disease: {disease}")
    print(f"Confidence: {confidence:.2f}%")