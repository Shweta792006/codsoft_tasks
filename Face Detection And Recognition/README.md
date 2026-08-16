# Face Detection and Recognition System

## 📌 Project Overview

This project is an AI-based Face Detection and Recognition System developed using Python, OpenCV, and Streamlit.

The system can detect faces in uploaded images and compare the detected face with a known face stored in the `known_faces` folder.

## 🚀 Features

- Detects faces from images
- Uses a pre-trained Haar Cascade classifier
- Stores known faces for comparison
- Recognizes a known person
- Identifies unknown persons
- Displays the detected face with a bounding box
- Provides an interactive Streamlit web interface

## 🛠️ Technologies Used

- Python
- OpenCV
- NumPy
- Streamlit
- Haar Cascade Classifier

## 📂 Project Structure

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

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone <your-github-repository-link>
cd Face_Recognition_System
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install required libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 🧠 How the System Works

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

## 📊 Recognition Logic

The system compares the detected face with the stored known face using image difference.

A lower difference score indicates greater similarity.

Current threshold:

```text
Score < 50  → Person Recognized: Shweta
Score >= 50 → Unknown Person
```

---

## 🖥️ Application Output

The Streamlit application displays:

* Number of faces detected
* Bounding box around the detected face
* Recognized person's name or "Unknown Person"
* Face difference score
* Uploaded image with the recognition result

---

## 🔮 Future Improvements

* Support multiple known faces
* Add real-time webcam face recognition
* Improve recognition accuracy using facial embeddings
* Use deep learning-based models such as FaceNet or ArcFace
* Improve performance under different lighting and facial angles

---

## 👩‍💻 Author

**Shweta Chhabra**

B.Tech Data Science

```
```
