
from PIL import Image
from src.predict import predict_image

# Replace this with the path to a test image
image_path = "data/test_image.jpg"

image = Image.open(image_path)

result = predict_image(image)

print("\n--- EcoVision AI Prediction ---")
print("Predicted category:", result["class"])
print("Confidence:", f'{result["confidence"] * 100:.2f}%')

print("\nAll class probabilities:")
for category, score in result["all_predictions"].items():
    print(f"{category}: {score * 100:.2f}%")
