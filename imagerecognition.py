
import torch
from torchvision import models
from PIL import Image

# Load pretrained ResNet-18 model
weights = models.ResNet18_Weights.IMAGENET1K_V1
model = models.resnet18(weights=weights)

# Set model to evaluation mode
model.eval()

# Prepare image preprocessing
preprocess = weights.transforms()

# Load image
img = Image.open("images.jpg").convert("RGB")
batch = preprocess(img).unsqueeze(0)

# Make prediction
with torch.no_grad():
    output = model(batch)

# Calculate probabilities
probs = torch.nn.functional.softmax(output[0], dim=0)

# Get predicted class
class_id = probs.argmax().item()
class_name = weights.meta["categories"][class_id]

# Get confidence score
confidence = probs[class_id].item()

# Display result
print(f"Prediction: {class_name} ({confidence * 100:.2f}%)")
