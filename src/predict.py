
import onnxruntime as ort
import numpy as np
from PIL import Image
from pathlib import Path

# Waste categories (must match training order)
CLASS_NAMES = [
    "cardboard",
    "glass",
    "metal",
    "paper",
    "plastic",
    "trash"
]

# Confidence threshold
CONFIDENCE_THRESHOLD = 0.60

# Load ONNX model
MODEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "models"
    / "waste_classifier.onnx"
)

session = ort.InferenceSession(
    str(MODEL_PATH),
    providers=["CPUExecutionProvider"]
)

input_name = session.get_inputs()[0].name


def predict_image(image):

    # Prepare image
    image = image.convert("RGB").resize((224, 224))

    image_array = np.asarray(image, dtype=np.float32)
    image_array = np.expand_dims(image_array, axis=0)

    # Run prediction
    predictions = session.run(
        None,
        {input_name: image_array}
    )[0][0]

    predicted_index = int(np.argmax(predictions))
    confidence = float(predictions[predicted_index])

    # Get all class probabilities
    all_predictions = {
        CLASS_NAMES[i]: float(predictions[i])
        for i in range(len(CLASS_NAMES))
    }

    # Check confidence
    if confidence < CONFIDENCE_THRESHOLD:
        return {
            "class": "unknown",
            "confidence": confidence,
            "all_predictions": all_predictions
        }

    # Return normal prediction
    return {
        "class": CLASS_NAMES[predicted_index],
        "confidence": confidence,
        "all_predictions": all_predictions
    }
