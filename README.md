# 🌱 EcoEye: Edge-Based Intelligent Littering Surveillance using Computer Vision

<p align="center">
  <img src="results/banner.png" width="100%">
</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange?logo=tensorflow)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-red?logo=opencv)
![MoViNet](https://img.shields.io/badge/MoViNet-A2-success)
![Edge AI](https://img.shields.io/badge/Edge-AI-brightgreen)
![License](https://img.shields.io/badge/License-MIT-green)

</p>

---

## 📄 Research Publication

This repository accompanies our research work:

> **Combining Object Detection and Temporal Action Recognition for Edge-Based Littering Surveillance and Risk Mapping**

**Authors**

Madhuri Karnik, Arnav C. Kale, Ishan S. Kadhe, Anushree S. Kendale, **Shreya M. Khatavkar**

> Publication details will be updated after acceptance.

---

## 🎥 Demonstration

<p align="center">

**(Replace the image below with your demo GIF or MP4 once uploaded to GitHub.)**

<img src="results/demo.gif" width="900">

</p>

The demonstration showcases EcoEye performing temporal action recognition on surveillance footage. The current implementation recognises three behavioural classes—**Littering**, **Litter**, and **Normal**—while generating event logs that can later be used for behavioural analytics and hotspot identification.

---

## 📑 Table of Contents

- [Why EcoEye](#-why-ecoeye)
- [Key Features](#-key-features)
- [Project Overview](#-project-overview)
- [System Architecture](#-system-architecture)
- [Custom Dataset](#-custom-dataset)
- [Model Architecture](#-model-architecture)
- [Results](#-results)
- [Dashboard](#-dashboard)
- [Repository Structure](#-repository-structure)
- [Future Work](#-future-work)
- [Citation](#-citation)

---

# 🌍 Why EcoEye?

Urban areas today are equipped with thousands of CCTV cameras that continuously monitor public spaces such as railway stations, bus terminals, parks, campuses, and marketplaces. Despite this extensive surveillance infrastructure, littering remains largely dependent on manual monitoring or post-event video inspection, making large-scale enforcement inefficient and resource intensive.

Most existing computer vision solutions address this problem by detecting **litter objects** using object detection models. While effective for identifying visible waste, these systems cannot determine **whether a littering event has actually occurred**. A discarded bottle lying on the ground, for example, is treated the same whether it has been present for several hours or has just been thrown by an individual.

EcoEye approaches this problem differently.

Instead of analysing isolated frames, EcoEye understands **human behaviour over time**. By analysing short temporal video sequences, the framework recognises whether a person is actively littering, distinguishes genuine littering events from pre-existing waste, and records behavioural events for further analysis.

The long-term vision of EcoEye is to build a lightweight, privacy-conscious surveillance framework capable of operating entirely on edge devices while providing actionable urban cleanliness insights.

---

## ✨ Key Features

- 🎥 Behaviour-aware surveillance using temporal action recognition
- 🧠 MoViNet-A2 based video understanding
- 📂 Custom-built surveillance dataset
- ⚡ Lightweight architecture suitable for edge deployment
- 📊 Automatic event logging and behavioural analytics
- 📈 Spatio-temporal heatmap generation
- 🔬 Reproducible training and inference pipeline
- 🧩 Modular design for future YOLOv8-Nano integration

---

# 📖 Project Overview

EcoEye is a modular computer vision framework designed to automate littering surveillance through behavioural understanding rather than conventional object detection alone.

The current implementation focuses on **temporal action recognition**, where short sequences of surveillance footage are analysed to classify human activities into one of three categories:

- **Littering**
- **Litter**
- **Normal**

Each prediction is automatically logged as a structured event, enabling the generation of behavioural statistics and spatio-temporal analytics.

The complete research framework extends this pipeline by integrating lightweight object detection, contextual validation, evidence generation, and hotspot analytics into a unified surveillance system suitable for deployment on resource-constrained edge devices.

At present, the repository includes:

| Module | Status |
|----------|:------:|
| Custom Dataset Creation | ✅ |
| Video Annotation Pipeline | ✅ |
| Automated Clip Extraction | ✅ |
| Dataset Label Generation | ✅ |
| MoViNet-A2 Training | ✅ |
| Sliding Window Inference | ✅ |
| Event Logging | ✅ |
| Behavioural Analytics | ✅ |
| Dashboard Prototype | ✅ |
| YOLOv8-Nano Integration | 🚧 In Progress |
| Contextual Event Validation | 🚧 In Progress |

---

# 🏗️ System Architecture

<p align="center">
    <img src="results/sys_arch.png" width="100%">
</p>

EcoEye follows a modular pipeline in which surveillance footage is progressively transformed into behavioural insights. Each stage is designed as an independent component, allowing future extensions without affecting the existing implementation.

The workflow consists of six major stages:

### 1. Video Acquisition

The framework accepts continuous surveillance footage from CCTV cameras, IP cameras, webcams, or previously recorded videos.

---

### 2. Video Preprocessing

Incoming videos are divided into overlapping temporal windows.

Each window undergoes:

- Uniform frame sampling
- Frame resizing
- RGB normalization
- Tensor preparation

These preprocessing steps ensure consistency between training and inference.

---

### 3. Temporal Action Recognition

The processed frame sequence is passed through the **MoViNet-A2** action recognition model.

Instead of analysing single images independently, MoViNet captures both spatial and temporal information, enabling the recognition of human actions across consecutive frames.

Each temporal window is classified as:

- **Littering**
- **Litter**
- **Normal**

---

### 4. Event Generation

Predicted actions are converted into structured behavioural events.

Each event contains information such as:

- Timestamp
- Predicted action
- Confidence score
- Event duration

These event records provide the foundation for behavioural analytics.

---

### 5. Behavioural Analytics

Detected events are aggregated to generate meaningful surveillance statistics.

The current implementation supports:

- Event frequency analysis
- Behavioural trend visualization
- Temporal activity summaries
- Heatmap generation

These analytics help transform raw model predictions into actionable insights.

---

### 6. Future Context-Aware Detection

The complete EcoEye framework will integrate a lightweight **YOLOv8-Nano** object detection module alongside the existing MoViNet pipeline.

The future architecture will confirm a littering event only when:

- a litter object is detected, and
- a littering action occurs within the same temporal context.

This contextual validation strategy is expected to significantly reduce false positives while improving the reliability of automated surveillance.

---

### Overall Pipeline

```
                Surveillance Video
                        │
                        ▼
               Video Preprocessing
                        │
                        ▼
          Sliding Window Frame Sampling
                        │
                        ▼
            MoViNet-A2 Action Recognition
                        │
                        ▼
      Littering │ Litter │ Normal Prediction
                        │
                        ▼
               Behavioural Event Logging
                        │
                        ▼
              Analytics & Heatmap Generation
                        │
                        ▼
                 Dashboard Visualization
```

The modular design adopted in EcoEye enables each component to evolve independently, making the framework scalable, reproducible, and well suited for future research in intelligent surveillance and edge AI.

# 📂 Custom Dataset

EcoEye uses a **custom-built surveillance dataset** specifically designed for littering action recognition. Since publicly available datasets primarily focus on static litter objects, this dataset captures **human behaviour** leading to littering, making it suitable for temporal action recognition.

<p align="center">
    <img src="results/class_distribution.png" width="650">
</p>

### Dataset Highlights

- 🎥 Custom surveillance videos
- 📝 Timestamp-based annotation pipeline
- 🎬 Automated clip extraction
- 🏷️ Three behavioural classes:
  - Littering
  - Litter
  - Normal
- ⚡ Dataset generation scripts included
- 📄 Detailed documentation available in `dataset/README.md`

> **Note:** The complete dataset is not included in this repository due to GitHub storage limitations. Sample videos and annotation files are provided for reproducibility.

---

# 🧠 Model Architecture

EcoEye currently implements **MoViNet-A2**, a lightweight video action recognition network developed by Google Research. The model analyses short temporal video sequences rather than individual frames, enabling it to recognise human behaviour in surveillance footage.

### Current Pipeline

```
Video
   │
   ▼
Sliding Window
   │
   ▼
Frame Sampling
   │
   ▼
MoViNet-A2
   │
   ▼
Action Classification
```

### Recognised Classes

| Class | Description |
|--------|-------------|
| Littering | Active litter disposal |
| Litter | Existing litter present |
| Normal | No litter-related activity |

> **Future Work:** The complete EcoEye framework will integrate **YOLOv8-Nano** with MoViNet-A2 to perform contextual littering detection using both object and action understanding.

---

# 📊 Results

The proposed MoViNet-based pipeline demonstrates reliable action recognition performance on the custom surveillance dataset while maintaining a lightweight architecture suitable for future edge deployment.

<p align="center">
    <img src="results/training_history.png" width="850">
</p>

### Performance Summary

| Metric | Value |
|---------|-------|
| Validation Accuracy | **97.78%** |
| Validation Loss | **0.1559** |
| Training Accuracy | **100%** |
| Best Epoch | **6** |
| Input Resolution | **172 × 172** |
| Frames per Clip | **8** |

<p align="center">
    <img src="results/final_graph.png" width="850">
</p>

<p align="center">
    <img src="results/heatmap_final.png" width="850">
</p>

The generated event statistics and heatmaps demonstrate EcoEye's ability to transform action recognition outputs into meaningful behavioural insights for urban cleanliness monitoring.

---

# 📈 Dashboard

EcoEye includes a lightweight monitoring dashboard that visualizes inference results and behavioural analytics in real time.

<p align="center">
    <img src="results/dashboard.png" width="900">
</p>

### Dashboard Features

- 📹 Live surveillance feed
- 🚨 Real-time event alerts
- 📊 Behaviour statistics
- 📈 Hourly activity trends
- 🔥 Littering heatmaps
- ⚙️ Performance metrics

The current dashboard serves as a prototype interface for monitoring surveillance events and will be extended with multi-camera support, evidence management, and advanced analytics in future versions.

# 📂 Repository Structure

```
EcoEye
│
├── dataset/                # Dataset annotations, scripts and samples
├── models/                 # Trained MoViNet model
├── training/               # Training & inference notebook
├── outputs/                # Sample inference videos
├── results/                # Training graphs and analytics
├── README.md

```

Refer to the individual `README.md` files inside each directory for detailed documentation.

---

# ⚡ Quick Start

1. Prepare the dataset following the instructions in `dataset/README.md`.
2. Open `training/EcoEye_MoViNet_Training.ipynb`.
3. Update dataset paths if required.
4. Run all notebook cells sequentially.
5. The notebook will:
   - preprocess the dataset,
   - train the model,
   - evaluate performance,
   - perform inference,
   - generate event logs,
   - export the trained model.

Sample output videos are available in the `outputs/` directory.

---

# 🔮 Future Work

The current repository implements the complete **MoViNet-based temporal action recognition** pipeline.

Planned enhancements include:

- ✅ YOLOv8-Nano based litter object detection
- ✅ Context-aware event validation
- ✅ Multi-camera surveillance support
- ✅ Edge deployment on Raspberry Pi and Jetson Nano
- ✅ Automatic evidence generation
- ✅ GPS-enabled hotspot mapping
- ✅ Cloud dashboard and notification system

---

# 📚 Citation

If you find this repository useful in your research, please consider citing the associated publication.

If the paper is accepted, this section will be updated with the official DOI and publication details.