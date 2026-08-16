import streamlit as st
import cv2
import numpy as np


# Page configuration
st.set_page_config(
    page_title="Face Recognition System",
    page_icon="👤",
    layout="centered"
)

st.title("👤 Face Detection and Recognition System")
st.write("Upload an image to detect and recognize a face.")


# Load Haar Cascade
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)


# Function to detect face
def detect_face(image):

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=10,
        minSize=(80, 80)
    )

    return faces, gray


# Load known face
known_image = cv2.imread("known_faces/Shweta.jpg")

known_faces, known_gray = detect_face(known_image)


# Upload image
uploaded_file = st.file_uploader(
    "Upload an image",
    type=["jpg", "jpeg", "png"]
)


if uploaded_file is not None:

    # Read uploaded image
    file_bytes = np.asarray(
        bytearray(uploaded_file.read()),
        dtype=np.uint8
    )

    image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

    # Detect faces
    faces, gray = detect_face(image)

    st.write("Number of faces detected:", len(faces))

    # Check if a face was detected
    if len(faces) == 0:

        st.warning("No face detected.")

    else:

        # Take first detected face
        x, y, w, h = faces[0]

        test_face = gray[y:y+h, x:x+w]

        # Make sure known face exists
        if len(known_faces) > 0:

            kx, ky, kw, kh = known_faces[0]

            known_face = known_gray[
                ky:ky+kh,
                kx:kx+kw
            ]

            # Resize both faces
            known_face = cv2.resize(
                known_face,
                (200, 200)
            )

            test_face = cv2.resize(
                test_face,
                (200, 200)
            )

            # Calculate difference
            difference = cv2.absdiff(
                known_face,
                test_face
            )

            score = difference.mean()

            # Recognition
            if score < 50:
                name = "Shweta"
                st.success("Person Recognized: Shweta")
            else:
                name = "Unknown Person"
                st.error("Unknown Person")

            st.write("Face difference score:", round(score, 2))

            # Draw rectangle
            cv2.rectangle(
                image,
                (x, y),
                (x + w, y + h),
                (255, 0, 0),
                2
            )

            # Add name above face
            cv2.putText(
                image,
                name,
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (255, 0, 0),
                2
            )

            # Convert BGR to RGB
            image_rgb = cv2.cvtColor(
                image,
                cv2.COLOR_BGR2RGB
            )

            # Display result
            st.image(
                image_rgb,
                caption="Recognition Result",
                use_container_width=True
            )

        else:

            st.error("No known face found in known_faces folder.")