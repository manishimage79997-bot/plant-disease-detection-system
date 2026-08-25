# plant-disease-detection-system
AI-based plant leaf disease detection system using deep learning

## Classification Module

The first module of the project focuses on plant disease classification.

A pretrained ResNet-50 model was used with transfer learning. The final classification layer was replaced to support the 38 plant disease classes in the PlantVillage dataset.

### Classification Pipeline

Dataset
↓
Image Preprocessing
↓
ResNet-50
↓
38-Class Classification
↓
Prediction
↓
Evaluation

### Results

| Metric | Result |
|---|---:|
| Number of Classes | 38 |
| Test Images | 10,948 |
| Test Accuracy | 96.36% |
| Macro Precision | 95.94% |
| Macro Recall | 94.82% |
| Macro F1-Score | 95.26% |

### Confusion Matrix

![Classification Confusion Matrix](results/confusion_matrix.png)

### Trained Model

The trained classification model is saved as:

`models/best_resnet50_classification.pth`

### Status

**Classification Module: COMPLETED**
