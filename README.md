
# ♻️ EcoVision AI

### AI-Powered Waste Classification System

EcoVision AI is a computer vision project that uses deep learning to classify waste images into six categories. It aims to make waste identification easier through an interactive web application.

## 🚀 Features

- Upload waste images for classification.
- AI-powered image recognition.
- Six waste categories.
- Prediction confidence scores.
- Probability breakdown for all categories.
- Unknown/uncertain result handling for low-confidence predictions.
- Interactive Streamlit frontend.

## 🧠 Waste Categories

The model recognizes:

- Cardboard
- Glass
- Metal
- Paper
- Plastic
- Trash

## 🛠️ Tech Stack

- Python
- TensorFlow / Keras
- MobileNetV2
- ONNX Runtime
- Streamlit
- NumPy
- Pillow

## 🏗️ Model Architecture

EcoVision AI uses MobileNetV2 with transfer learning.

The model accepts RGB images resized to 224 × 224 pixels and produces predictions across six waste categories.

## 📊 Model Performance

Previously recorded test accuracy: **80.68%**

The model was evaluated using a separate test dataset.

Performance may vary depending on image quality, lighting, object appearance and background.

## 📁 Project Structure

```text
EcoVision-AI/
│
├── app/
│   └── main.py
│
├── models/
│   ├── best_ecovision_model.keras
│   └── waste_classifier.onnx
│
├── notebooks/
│
├── src/
│   └── predict.py
│
├── test_prediction.py
├── .gitignore
└── README.md
```

## ⚙️ Installation

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Navigate to the project:

```bash
cd EcoVision-AI
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate it:

Windows:

```bash
.venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install streamlit onnxruntime numpy pillow
```

6. Run the application:

```bash
python -m streamlit run app/main.py
```

## ⚠️ Limitations

- The model is trained for six specific waste categories.
- Unfamiliar objects may still receive incorrect classifications.
- Low-confidence predictions are marked as uncertain.
- Confidence scores do not guarantee prediction correctness.

## 👨‍💻 Project Status

Version 1.0 — Core classification application implemented.

## 📜 License

To be decided.
```
