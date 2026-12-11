# 🔥 Real-Time Fire Detection and Alert System

A real-time fire detection system that uses Deep Learning and computer vision to identify fire through a webcam. When fire is detected, the system triggers an audible alarm and sends a desktop notification to alert the user.

## 📌 Project Overview

This project uses **MobileNetV2 Transfer Learning** to classify webcam frames into two categories:

- 🔥 Fire
- ✅ No Fire

The trained model processes live webcam frames and displays the prediction on the screen. When fire is detected, an alert is triggered to notify the user.

## 🛠️ Technologies Used

- Python
- TensorFlow / Keras
- MobileNetV2
- OpenCV
- NumPy
- Plyer

## 🧠 Model Details

- **Model:** MobileNetV2
- **Approach:** Transfer Learning
- **Pre-trained Weights:** ImageNet
- **Input Image Size:** 224 × 224
- **Classification:** Binary Classification
- **Classes:** Fire and No Fire

The MobileNetV2 base model is used as a feature extractor, with a custom classification layer added for fire detection.

## 📂 Dataset

The model was trained using the **Fire Dataset** by `phylake1337` from Kaggle.

Dataset classes:
- `fire_images`
- `non_fire_images`

The dataset contains 999 images:
- 755 fire images
- 244 non-fire images

The dataset was divided into 80% training data and 20% testing data.

## ⚙️ Features

- Real-time fire detection using a webcam.
- Deep learning-based image classification.
- Live prediction displayed on the webcam window.
- Red text for fire detection and green text for no fire detection.
- Audible alert when fire is detected.
- Desktop notification for fire alerts.
- Repeated alerts are suppressed while the same fire detection event continues.

## 🔔 Alert System

When the model predicts fire:

- An audible beep is played using Python's built-in `winsound` module.
- A desktop notification is displayed using Plyer.

**Note:** The `winsound` module is Windows-specific.

## ⚠️ Limitations

- The model classifies the entire webcam frame; it does not locate or draw bounding boxes around flames.
- Its predictions depend on the quality and variety of the training dataset.
- Small flames and unfamiliar environments may not be detected reliably.
- Certain objects or lighting conditions may produce false-positive predictions.

This project is an educational prototype and should not be used as a replacement for certified fire detection or safety systems.

## 🔮 Future Enhancements

- Expand the dataset with more diverse fire and non-fire images.
- Improve detection performance in different lighting conditions.
- Explore object detection for identifying the location of flames.
- Develop a web-based interface for easier access.

⭐ If you find this project interesting, consider giving the repository a star!
