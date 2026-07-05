# EcoEye Dataset Creation

## Overview

The EcoEye dataset is a custom-built video dataset developed for temporal action recognition of littering activities in surveillance environments. Since publicly available datasets primarily focus on static litter object detection, this dataset was created specifically to capture human behavior associated with littering.

The dataset has been designed to support the training and evaluation of lightweight video action recognition models such as MoViNet for deployment on edge devices.

---

# Dataset Pipeline

The dataset creation process consisted of the following stages:

1. Video Collection
2. Timestamp Annotation
3. Clip Extraction
4. Dataset Label Generation
5. Data Preprocessing
6. Dataset Splitting
7. Data Augmentation

---

# 1. Video Collection

Raw surveillance videos were collected from multiple sources, including:

- Publicly available CCTV footage
- Self-recorded surveillance videos
- Simulated littering scenarios

The collected videos contain diverse environments including:

- Indoor locations
- Outdoor public areas
- Different lighting conditions
- Multiple camera viewpoints
- Various background complexities

The objective was to create a dataset that closely resembles real-world surveillance footage.

The original videos are stored in:

```
raw_videos/
```

These videos are **not included** in this repository because of GitHub storage limitations.

---

# 2. Timestamp Annotation

Instead of manually extracting thousands of clips, each raw video was first annotated using timestamp ranges.

Each annotation contains:

- Video filename
- Start timestamp
- End timestamp
- Action label

Example:

| video_file | start_time | end_time | label |
|------------|------------|----------|--------|
| camera1.mp4 | 00:00:15 | 00:00:18 | littering |
| camera1.mp4 | 00:00:42 | 00:00:45 | normal |

These annotations are stored in:

```
labels/timestamps.csv
```

---

# 3. Clip Extraction

The annotated timestamps were converted into fixed-duration video clips using FFmpeg.

The extraction process is automated through:

```
scripts/extract_clips.py
```

Each extracted clip is automatically assigned to its corresponding class folder.

Example:

```
clips/

    litter/

    littering/

    normal/
```

The extraction script generates consistently named clips for efficient dataset organization.

---

# 4. Label Generation

After clip extraction, a label generation script automatically creates the training CSV used by the model.

The script:

```
scripts/generate_labels.py
```

produces

```
labels/dataset_labels.csv
```

Each row contains:

- clip path
- numerical class ID
- class name

Example:

| clip_path | label_id | label_name |
|-----------|-----------|------------|
| clips/littering/littering_001.mp4 | 0 | littering |
| clips/normal/normal_005.mp4 | 1 | normal |

---

# 5. Dataset Classes

The current action recognition dataset consists of three classes:

| Class | Description |
|--------|-------------|
| littering | A person actively throwing or dropping waste |
| normal | Regular human activities without littering |
| litter | Presence of litter without an active littering action |

These classes allow the action recognition model to distinguish actual littering events from scenes where litter already exists.

---

# 6. Preprocessing

Before training, every video clip undergoes preprocessing.

The preprocessing pipeline includes:

- Uniform frame sampling
- Frame resizing
- RGB normalization
- Fixed clip length generation
- Tensor conversion

Each clip is converted into a sequence of uniformly sampled frames compatible with the MoViNet architecture.

---

# 7. Dataset Split

The dataset is divided into:

- Training set
- Validation set

using stratified sampling to preserve class balance.

The training notebook performs this split automatically before model training.

---

# 8. Data Augmentation

To improve model generalization, several augmentation techniques are applied during training.

These include:

- Horizontal flipping
- Random brightness adjustment
- Contrast variation
- Random scaling
- Translation
- Gaussian noise

These augmentations simulate real-world surveillance conditions such as:

- Illumination changes
- Camera angle variation
- Background clutter
- Object scale differences

---

# Repository Contents

This repository contains:

- Dataset annotation files
- Dataset generation scripts
- Sample videos
- Sample clips

The complete dataset is not included due to GitHub storage limitations.

---

# Dataset Availability

The complete EcoEye dataset includes:

- Raw surveillance videos
- Extracted clips
- Annotation files
- Training labels

The full dataset will be released separately after the completion of the project and associated research publication.

---

# Citation

If you use this dataset in your research, please cite the associated EcoEye publication once available.