# 🌿 Plant Disease Classification

An end-to-end deep learning project for identifying diseases in tomato leaves using Convolutional Neural Networks (CNNs), Transfer Learning and Fine-tuning.

The project covers the complete machine learning lifecycle, from dataset exploration and model development to containerization and cloud deployment.

## Live Application

[Launch Plant Disease Classification App](https://plant-disease-classification-qttv.onrender.com/)

The application is deployed on Render using Docker. Users can upload a tomato leaf image and receive a disease prediction along with the model's confidence score.

> The application is hosted on a free instance and may take some time to start after inactivity.

## Project Objectives

- Understand and implement an end-to-end image classification pipeline.
- Develop a custom CNN from scratch.
- Improve model generalization using data augmentation and dropout.
- Implement transfer learning using a pretrained ResNet18 model.
- Fine-tune the pretrained model to improve classification performance.
- Compare multiple models using a held-out test dataset.
- Develop an interactive inference application using Streamlit.
- Containerize the application using Docker.
- Deploy the application on the cloud.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| PyTorch | Deep learning framework |
| Torchvision | Image transformations and pretrained models |
| NumPy | Numerical operations |
| Pandas | Data analysis and evaluation |
| Matplotlib | Data visualization |
| Scikit-learn | Stratified dataset splitting |
| Pillow | Image processing |
| Jupyter Notebook | Experimentation and model development |
| Streamlit | Web application |
| Docker | Application containerization |
| Docker Hub | Container image registry |
| Render | Cloud deployment |
| Git and GitHub | Version control |

## Dataset

The project uses a subset of the PlantVillage dataset containing six tomato leaf classes.

**Dataset source:** [PlantVillage Dataset — Kaggle](https://www.kaggle.com/datasets/emmarex/plantdisease)

### Dataset Overview

| Property | Value |
|---|---|
| Total images | 9,350 |
| Image dimensions | 256 × 256 |
| Image format | RGB |
| Number of classes | 6 |
| Problem type | Multiclass image classification |

### Class Distribution

| Class | Number of Images |
|---|---:|
| Tomato Bacterial Spot | 2,127 |
| Tomato Early Blight | 1,000 |
| Tomato Late Blight | 1,909 |
| Tomato Leaf Mold | 952 |
| Tomato Septoria Leaf Spot | 1,771 |
| Tomato Healthy | 1,591 |
| **Total** | **9,350** |

## Project Workflow

```text
Dataset Collection
        ↓
Exploratory Data Analysis
        ↓
Data Preprocessing and Splitting
        ↓
Baseline CNN
        ↓
Improved CNN
        ↓
ResNet18 Transfer Learning
        ↓
ResNet18 Fine-tuning
        ↓
Model Evaluation and Selection
        ↓
Inference Pipeline
        ↓
Streamlit Application
        ↓
Docker Containerization
        ↓
Docker Hub
        ↓
Render Cloud Deployment
```

## 1. Exploratory Data Analysis

Exploratory Data Analysis was performed to understand the dataset before model training.

The following checks were performed:

- Total number of images and classes.
- Class-wise image distribution.
- Image dimensions and color channels.
- Visualization of sample images.
- Corrupted image detection.
- Class imbalance analysis.

All selected images were found to have dimensions of 256 × 256 with three RGB channels. No corrupted images were identified.

## 2. Data Preprocessing

### Dataset Splitting

The dataset was divided using stratified splitting with a random seed of 42 to maintain similar class distributions across all subsets.

| Dataset | Percentage | Images |
|---|---:|---:|
| Training | 70% | 6,545 |
| Validation | 15% | 1,402 |
| Testing | 15% | 1,403 |

The training dataset was used to learn model parameters, the validation dataset was used for model development and checkpoint selection, and the test dataset was used for final performance evaluation.

### Image Transformations

For the custom CNN models:

- Resize images to 128 × 128.
- Convert images into PyTorch tensors.

For ResNet18:

- Resize images to 224 × 224.
- Convert images into PyTorch tensors.
- Normalize images using ImageNet statistics.

ImageNet normalization values:

```python
mean = [0.485, 0.456, 0.406]
std = [0.229, 0.224, 0.225]
```

### Data Augmentation

The improved CNN and ResNet18 training pipelines used:

- Random horizontal flipping.
- Random rotation up to 15 degrees.

Data augmentation was applied only to training images to improve generalization without introducing random transformations into validation and testing.

## 3. Model Development

Four model configurations were developed and evaluated.

### Model 1 — Baseline CNN

A custom Convolutional Neural Network was developed from scratch to establish baseline performance.

Architecture:

```text
Input: 3 × 128 × 128

Conv2d: 3 → 16
ReLU
MaxPooling

Conv2d: 16 → 32
ReLU
MaxPooling

Conv2d: 32 → 64
ReLU
MaxPooling

Flatten
Linear: 16384 → 128
ReLU
Linear: 128 → 6

Output: 6 class logits
```

Training configuration:

- Loss function: CrossEntropyLoss
- Optimizer: Adam
- Learning rate: 0.001
- Epochs: 10

The baseline model provided a reference for measuring subsequent improvements.

### Model 2 — Improved CNN

The baseline architecture was improved using:

- Dropout with a probability of 0.5.
- Random horizontal flipping.
- Random rotation.
- Model checkpoint selection based on validation loss.

These techniques were introduced to reduce overfitting and improve performance on unseen images.

### Model 3 — ResNet18 Transfer Learning

A pretrained ResNet18 model trained on ImageNet was used for feature extraction.

Implementation:

- Load pretrained ResNet18 weights.
- Freeze the pretrained backbone parameters.
- Replace the original classification layer with a six-class classification layer.
- Train only the new classification layer.
- Keep the frozen backbone in evaluation mode.

```python
model.fc = nn.Linear(512, 6)
```

Training configuration:

- Optimizer: Adam
- Learning rate: 0.001
- Loss function: CrossEntropyLoss
- Epochs: 10

Transfer learning allowed the model to reuse previously learned visual features rather than learning all features from scratch.

### Model 4 — Fine-tuned ResNet18

The feature extraction model was further improved through partial fine-tuning.

Implementation:

- Load the trained ResNet18 feature extraction checkpoint.
- Freeze the earlier network layers.
- Unfreeze the final residual block (`layer4`).
- Unfreeze the classification layer (`fc`).
- Train using a smaller learning rate.
- Save the best model based on validation loss.

Training configuration:

| Parameter | Value |
|---|---|
| Optimizer | Adam |
| Learning rate | 0.0001 |
| Epochs | 5 |
| Total parameters | 11,179,590 |
| Trainable parameters | 8,396,806 |
| Frozen parameters | 2,782,784 |

Fine-tuning allowed higher-level visual features to adapt specifically to tomato leaf disease patterns.

## 4. Model Evaluation

All four models were evaluated using the same held-out test dataset containing 1,403 images.

### Performance Comparison

| Model | Test Loss | Test Accuracy |
|---|---:|---:|
| Baseline CNN | 0.3653 | 89.31% |
| Improved CNN | 0.2069 | 91.45% |
| ResNet18 Feature Extraction | 0.2234 | 92.37% |
| **Fine-tuned ResNet18** | **0.0367** | **98.79%** |

### Final Model Performance

| Metric | Result |
|---|---:|
| Training accuracy — final epoch | 98.92% |
| Validation accuracy — final epoch | 98.29% |
| Test accuracy | 98.79% |
| Correct test predictions | 1,386 |
| Incorrect test predictions | 17 |
| Total test images | 1,403 |

The fine-tuned ResNet18 model achieved the highest test accuracy and lowest test loss.

It improved test accuracy by approximately 9.48 percentage points compared with the baseline CNN.

Therefore, the fine-tuned ResNet18 model was selected for deployment.

## 5. Inference Pipeline

A separate inference module was developed to make predictions without retraining the model.

The inference pipeline performs the following operations:

1. Initialize the ResNet18 architecture.
2. Load the saved model weights.
3. Set the model to evaluation mode.
4. Convert the uploaded image to RGB.
5. Resize and normalize the image.
6. Add a batch dimension.
7. Perform forward propagation without gradient computation.
8. Apply Softmax to obtain class probabilities.
9. Identify the predicted class and confidence score.

```text
Uploaded Image
      ↓
RGB Conversion
      ↓
Resize (224 × 224)
      ↓
Tensor Conversion
      ↓
Normalization
      ↓
Fine-tuned ResNet18
      ↓
Softmax
      ↓
Disease Prediction + Confidence
```

The inference module is implemented in `src/inference.py`.

## 6. Streamlit Application

An interactive web application was developed using Streamlit.

Features:

- Tomato leaf image upload.
- Uploaded image preview.
- Disease prediction.
- Healthy or diseased status.
- Model confidence score.
- Confidence progress bar.
- Supported disease classes.
- Model performance information.
- Invalid image handling.

Streamlit resource caching is used to avoid unnecessarily reloading the model during application reruns.

## 7. Docker Containerization

The application was containerized using Docker to provide a portable and consistent execution environment.

The Docker image includes:

- Python 3.12 slim base image.
- CPU-compatible PyTorch and Torchvision.
- Application dependencies.
- Streamlit application.
- Inference module.
- Trained ResNet18 model weights.

The raw dataset, training notebooks and intermediate model checkpoints are excluded from the Docker image because they are not required for inference.

### Container Specifications

| Property | Value |
|---|---|
| Image size | Approximately 2.15 GB |
| Application port | 8501 |
| Local runtime memory | Approximately 349 MiB |
| Inference device | CPU |

The container was tested locally before being published to Docker Hub.

## 8. Cloud Deployment

The Docker image was published to Docker Hub and deployed on Render using a managed web service.

Deployment architecture:

```text
User Browser
      ↓
Render Web Service
      ↓
Docker Container
      ↓
Streamlit Application
      ↓
PyTorch Inference Pipeline
      ↓
Fine-tuned ResNet18
      ↓
Prediction Result
```

Deployment configuration:

- Deployment source: Docker Hub image.
- Hosting provider: Render.
- Instance type: Free.
- Application port: 8501.
- Health check endpoint: `/_stcore/health`.
- Inference environment: CPU.

The deployed application was successfully tested through an incognito browser.

## Project Structure

```text
Plant_Disease_Classification/
│
├── app/
│   └── app.py
│
├── src/
│   └── inference.py
│
├── notebooks/
│   └── Model development and evaluation notebooks
│
├── models/
│   └── resnet18_finetuned.pth
│
├── outputs/
│   ├── all_model_predictions.csv
│   └── test_results.csv
│
├── .dockerignore
├── .gitignore
├── Dockerfile
├── requirements.txt
└── README.md
```

## Running the Application Locally

### 1. Navigate to the project directory

```bash
cd Plant_Disease_Classification
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.txt
```

### 5. Run the application

Ensure the trained model checkpoint is available at `models/resnet18_finetuned.pth`.

```bash
streamlit run app/app.py
```

Open:

http://localhost:8501

## Running with Docker

Ensure Docker is installed and running.

### Build the Docker image

```bash
docker build -t plant-disease:v1 .
```

### Run the container

```bash
docker run -d --name plant-disease-app -p 8501:8501 plant-disease:v1
```

Open:

http://localhost:8501

### Monitor the container

```bash
docker stats plant-disease-app
```

### View application logs

```bash
docker logs plant-disease-app
```

### Stop the container

```bash
docker stop plant-disease-app
```

## Key Learnings

Through this project, I gained practical experience in:

- Image dataset exploration and preprocessing.
- Stratified dataset splitting.
- Custom CNN architecture development.
- PyTorch training and validation pipelines.
- Overfitting and regularization techniques.
- Data augmentation.
- Transfer learning and feature extraction.
- Partial fine-tuning of pretrained networks.
- Model checkpointing and evaluation.
- Model inference and Softmax probabilities.
- Streamlit application development.
- Docker images, containers and registries.
- Container resource monitoring.
- Cloud deployment using a managed PaaS platform.

## Limitations

- The model supports only six tomato leaf classes.
- The PlantVillage dataset primarily contains images captured under controlled conditions.
- Performance on real-world agricultural images may differ from the reported test accuracy.
- Duplicate image detection was not performed.
- The classifier always predicts one of the supported classes, even for unrelated images.
- Softmax confidence does not guarantee prediction correctness.
- Free cloud hosting has limited computational resources and may introduce cold-start delays.

This application is intended for educational and demonstration purposes and should not replace professional agricultural diagnosis.

## Future Improvements

- Expand the dataset to include additional plants and diseases.
- Collect and evaluate real-world agricultural images.
- Detect unsupported or unrelated input images.
- Explore model quantization and inference optimization.
- Reduce Docker image size.
- Evaluate model performance using additional classification metrics.

## Author

**Jitender Sarswat**

Developed as part of my Machine Learning and Deep Learning project portfolio, with a focus on practical implementation, model development, containerization and cloud deployment.