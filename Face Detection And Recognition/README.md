# Face Detection and Recognition System

## Project Overview

This project is an AI-based Face Detection and Recognition System developed using Python, OpenCV, and Streamlit.
The system can detect faces in uploaded images and compare the detected face with a known face stored in the `known_faces` folder.

## Features
- Uses a pre-trained Haar Cascade classifier
- Stores known faces for comparison
- Displays the detected face with a bounding box
- Provides an interactive Streamlit web interface

## Technologies Used

- Python
- OpenCV
- NumPy
- Streamlit
- Haar Cascade Classifier

## Project Structure

```text
Face_Recognition_System
│
├── app.py
├── face_detection.py
├── face_recognition_system.py
├── requirements.txt
├── README.md
│
└── known_faces
    └── Shweta.jpg


## How the System Works

1. The user uploads an image through the Streamlit interface.
2. The image is converted into grayscale.
3. A pre-trained Haar Cascade classifier detects faces.
4. The detected face is extracted from the image.
5. The detected face is compared with the known face stored in the `known_faces` folder.
6. A face difference score is calculated.
7. Based on the similarity threshold, the system displays:

   * **Person Recognized: Shweta**
   * **Unknown Person**

---

# Recognition Logic

The system compares the detected face with the stored known face using image difference.
A lower difference score indicates greater similarity.

Current threshold:
Score < 50  → Person Recognized: Shweta
Score >= 50 → Unknown Person


