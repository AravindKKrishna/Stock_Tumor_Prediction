# 🧠 Brain Stroke and Brain Tumor Detection Using Deep Learning

## 📌 Overview
This project presents a deep learning–based medical image classification system for detecting **Brain Stroke** and **Brain Tumor** from brain imaging data (CT and MRI scans).  
Advanced **Convolutional Neural Network (CNN)** architectures such as **EfficientNetB3**, **DenseNet121**, and an **Ensemble Model** are implemented to achieve high accuracy and robust performance.

The system aims to assist in **early diagnosis and clinical decision support** by providing fast and reliable predictions.

---

## 🎯 Objectives
- Detect **Brain Stroke** from CT scan images  
- Detect **Brain Tumor** from brain MRI images  
- Compare performance of different CNN architectures  
- Improve classification accuracy using **ensemble learning**

---

## 🗂️ Datasets Used

### 🧠 Brain Stroke Dataset
- **Source:** Kaggle – Brain Stroke CT Image Dataset  
- **Classes:**  
  - Normal  
  - Stroke  
- **Total Images:** 2501  
- **Image Modality:** CT Scan  

### 🧠 Brain Tumor Dataset
- **Source:** Kaggle – Brain Tumor Dataset  
- **Classes:** Tumor / No Tumor (or multi-class depending on dataset)  
- **Image Modality:** MRI Scan  

---

## 🛠️ Tech Stack
- **Programming Language:** Python  
- **Deep Learning Framework:** TensorFlow, Keras  
- **Models Used:** EfficientNetB3, DenseNet121  
- **Libraries:** NumPy, Pandas, OpenCV, PIL  
- **Visualization:** Matplotlib  
- **Evaluation:** Scikit-learn  

---

## 🔄 Data Preprocessing
- Image resizing to required input dimensions  
- RGB image conversion  
- Pixel value normalization  
- Train–test split (90% training, 10% testing)  
- Label encoding  
- Sample image visualization  

---

## 🧠 Models Implemented

### 1️⃣ EfficientNetB3
- Pretrained on ImageNet  
- Global Average Pooling  
- Fully connected layers with Dropout  
- Binary classification using Sigmoid activation  

**Test Accuracy:** **96%**

---

### 2️⃣ DenseNet121
- Dense feature reuse and efficient gradient flow  
- Effective for medical image classification  

**Test Accuracy:** **82%**

---

### 3️⃣ Ensemble Model (EfficientNetB3 + DenseNet121)
- Combined prediction probabilities from both models  
- Threshold-based final classification  
- Reduced false positives and false negatives  

**🔥 Best Performance**
- **Accuracy:** **98.8%**  
- **Precision:** 0.99  
- **Recall:** 0.99  
- **F1-Score:** 0.99  

---

## 📊 Evaluation Metrics
- Accuracy  
- Precision  
- Recall  
- F1-Score  
- Confusion Matrix  
- ROC Curve & AUC  

---

## 📈 Results Summary

| Model | Accuracy |
|------|----------|
| EfficientNetB3 | 96% |
| DenseNet121 | 82% |
| **Ensemble Model** | **98.8%** ⭐ |

---

## 🚀 How to Run the Project

1. Clone the repository  
```bash
git clone https://github.com/your-username/your-repository-name.git
# 🧠 Brain Stroke and Brain Tumor Detection Using Deep Learning

## 📌 Overview
This project presents a deep learning–based medical image classification system for detecting **Brain Stroke** and **Brain Tumor** from brain imaging data (CT and MRI scans).  
Advanced **Convolutional Neural Network (CNN)** architectures such as **EfficientNetB3**, **DenseNet121**, and an **Ensemble Model** are implemented to achieve high accuracy and robust performance.

The system aims to assist in **early diagnosis and clinical decision support** by providing fast and reliable predictions.

---

## 🎯 Objectives
- Detect **Brain Stroke** from CT scan images  
- Detect **Brain Tumor** from brain MRI images  
- Compare performance of different CNN architectures  
- Improve classification accuracy using **ensemble learning**

---

## 🗂️ Datasets Used

### 🧠 Brain Stroke Dataset
- **Source:** Kaggle – Brain Stroke CT Image Dataset  
- **Classes:**  
  - Normal  
  - Stroke  
- **Total Images:** 2501  
- **Image Modality:** CT Scan  

### 🧠 Brain Tumor Dataset
- **Source:** Kaggle – Brain Tumor Dataset  
- **Classes:** Tumor / No Tumor (or multi-class depending on dataset)  
- **Image Modality:** MRI Scan  

---

## 🛠️ Tech Stack
- **Programming Language:** Python  
- **Deep Learning Framework:** TensorFlow, Keras  
- **Models Used:** EfficientNetB3, DenseNet121  
- **Libraries:** NumPy, Pandas, OpenCV, PIL  
- **Visualization:** Matplotlib  
- **Evaluation:** Scikit-learn  

---

## 🔄 Data Preprocessing
- Image resizing to required input dimensions  
- RGB image conversion  
- Pixel value normalization  
- Train–test split (90% training, 10% testing)  
- Label encoding  
- Sample image visualization  

---

## 🧠 Models Implemented

### 1️⃣ EfficientNetB3
- Pretrained on ImageNet  
- Global Average Pooling  
- Fully connected layers with Dropout  
- Binary classification using Sigmoid activation  

**Test Accuracy:** **96%**

---

### 2️⃣ DenseNet121
- Dense feature reuse and efficient gradient flow  
- Effective for medical image classification  

**Test Accuracy:** **82%**

---

### 3️⃣ Ensemble Model (EfficientNetB3 + DenseNet121)
- Combined prediction probabilities from both models  
- Threshold-based final classification  
- Reduced false positives and false negatives  

**🔥 Best Performance**
- **Accuracy:** **98.8%**  
- **Precision:** 0.99  
- **Recall:** 0.99  
- **F1-Score:** 0.99  

---

## 📊 Evaluation Metrics
- Accuracy  
- Precision  
- Recall  
- F1-Score  
- Confusion Matrix  
- ROC Curve & AUC  

---

## 📈 Results Summary

| Model | Accuracy |
|------|----------|
| EfficientNetB3 | 96% |
| DenseNet121 | 82% |
| **Ensemble Model** | **98.8%** ⭐ |

---

