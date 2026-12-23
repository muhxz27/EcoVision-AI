
<div align="center">

# ♻️ EcoVision AI

### AI-Powered Waste Classification System

**Making waste identification smarter, one image at a time.**

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-red?logo=streamlit)](https://streamlit.io)
[![ONNX](https://img.shields.io/badge/ONNX-Runtime-purple)](https://onnx.ai/)

</div>
# ♻️ EcoVision AI

### AI-Powered Waste Classification System

EcoVision AI is a computer vision project that uses deep learning to classify waste images into six categories. It aims to make waste identification easier through an interactive web application.

## 🌍 About the Project

EcoVision AI is a deep learning-based waste classification application built using **MobileNetV2 transfer learning**.

Users can upload an image of a waste item, and the model predicts which of the six supported categories it belongs to.

The application also displays confidence scores and a probability breakdown to make predictions easier to understand.

Built as a practical exploration of computer vision, deep learning, and AI-powered sustainability.

## 🚀 Live Demo

Try the deployed application here:

**[Launch EcoVision AI](https://ecovision-ai-mz.streamlit.app/)**

## 🎬 Project Demo

![EcoVision AI Demo](assets/ecovision-demo.gif)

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

| Metric | Result |
|---|---:|
| Test Accuracy | **80.68%** |
| Number of Classes | 6 |
| Input Image Size | 224 × 224 |
| Model Architecture | MobileNetV2 |

The model was evaluated on a separate test dataset containing images from all six waste categories.

Performance may vary depending on image quality, lighting, object appearance, and background.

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
│   └── 01_dataset_exploration.ipynb
│
├── src/
│   └── predict.py
│
├── data/                  # Excluded from GitHub
│
├── main.py
├── test_prediction.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation

1. Clone the repository:

```bash
git clone https://github.com/muhxz27/EcoVision-AI.git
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

This project is currently available for educational and portfolio purposes.
