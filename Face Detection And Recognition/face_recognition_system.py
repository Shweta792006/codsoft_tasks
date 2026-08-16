import cv2

# Load Haar Cascade
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)


# Function to detect and crop face
def get_face(image_path):
    image = cv2.imread(image_path)

    if image is None:
        print("Could not load:", image_path)
        return None, None

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=7
    )

    if len(faces) == 0:
        print("No face detected in:", image_path)
        return None, None

    # Take the first detected face
    x, y, w, h = faces[0]

    face = gray[y:y+h, x:x+w]

    return face, image


# Get known face
known_face, known_image = get_face("known_faces/Shweta.jpg")

# Get test face
test_face, test_image = get_face("testing.jpeg")


if known_face is not None and test_face is not None:

    # Resize both faces to same size
    known_face = cv2.resize(known_face, (200, 200))
    test_face = cv2.resize(test_face, (200, 200))

    # Compare the two faces
    difference = cv2.absdiff(known_face, test_face)

    # Calculate average difference
    score = difference.mean()

    print("Face difference score:", score)

    # Threshold
    if score < 50:
        print("Person Recognized: Shweta")
    else:
        print("Unknown Person")

else:
    print("Recognition could not be performed.")