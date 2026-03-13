---

# Fish Target Detection using YOLO

## Project Overview

Fish Target Detection is a computer vision project that focuses on detecting and identifying fish in underwater environments using deep learning techniques. The system utilizes the **YOLO (You Only Look Once) object detection model** to accurately detect fish targets in underwater images and videos.

This project aims to support applications such as **marine research, fish population monitoring, and automated underwater surveillance** by providing an efficient and real-time detection system.

---

## Features

* Detects fish targets in underwater images
* Uses **YOLO-based object detection**
* Image preprocessing for improved detection performance
* Visualization of detected fish with bounding boxes
* Notebook-based experimentation and model training
* Easy to extend for real-time underwater video detection

---

## Tech Stack

* **Python**
* **YOLO (Object Detection Model)**
* **OpenCV**
* **NumPy**
* **Matplotlib**
* **Jupyter Notebook**
* **TensorFlow / PyTorch (depending on implementation)**

---

## Project Structure

```
FishTargetDetection_Group18
│
├── Data_Preprocessing.ipynb      # Dataset cleaning and preprocessing
├── yolo.ipynb                    # YOLO model training and detection
├── dataset/                      # Fish image dataset
├── models/                       # Trained model files
├── results/                      # Detection outputs
└── README.md                     # Project documentation
```

## Usage

1. Run preprocessing notebook:

```
Data_Preprocessing.ipynb
```

2. Train or run detection using:

```
yolo.ipynb
```

3. The model will detect fish targets and display **bounding boxes around detected fish**.

Applications

* Marine ecosystem monitoring
* Fish population analysis
* Underwater robotics
* Automated fisheries management
* Environmental research

Sample Output

The model detects fish in underwater images and highlights them with bounding boxes for easy identification.

Future Improvements

* Real-time underwater video detection
* Multi-species fish classification
* Model optimization for edge devices
* Integration with underwater drones
