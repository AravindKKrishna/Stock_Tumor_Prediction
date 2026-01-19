# 🧠 MRI Brain Tumor Detection using CNN  
### EfficientNet-B3 & DenseNet121 (Ensemble Model)

A deep learning–based web application for detecting **brain tumors from MRI images** using an **ensemble of CNN models (EfficientNet-B3 and DenseNet121)**. The system is deployed using a **Flask web interface** for real-time prediction.

---

## 📌 Project Description

Early and accurate detection of brain tumors is critical for effective treatment. This project uses **Convolutional Neural Networks (CNNs)** to automatically analyze MRI brain scans and classify them as **Tumor** or **No Tumor**.

To improve accuracy and robustness, an **ensemble learning approach** is adopted by combining predictions from **EfficientNet-B3** and **DenseNet121**, two powerful pre-trained deep learning architectures.

---

## 🧠 Models Used

### 🔹 EfficientNet-B3
- Optimized CNN architecture with compound scaling
- High accuracy with fewer parameters
- Suitable for medical image classification

### 🔹 DenseNet121
- Dense connections between layers
- Efficient feature reuse
- Strong gradient flow for deep networks

### 🔹 Ensemble Model
- Combines predictions from both CNN models
- Improves generalization and reduces overfitting
- Final trained model saved as `ensemble_model.h5`

---

## 🛠️ Tech Stack

- Python  
- TensorFlow / Keras  
- CNN (EfficientNet-B3 & DenseNet121)  
- Flask  
- OpenCV  
- NumPy  
- HTML, CSS  

---

## 🚀 Features

- Upload MRI brain images
- Ensemble CNN-based tumor prediction
- Pre-trained deep learning model
- Real-time inference using Flask
- Simple and user-friendly web interface

---

## 📂 Project Structure

