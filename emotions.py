# Author - Ashish Kumar
# Finalized for Keras 3 / TensorFlow 2.x Compatibility

import cv2
import numpy as np
from keras.models import load_model
from statistics import mode
from utils.datasets import get_labels
from utils.inference import draw_text, draw_bounding_box, apply_offsets
from utils.preprocessor import preprocess_input

# --- 1. SETTINGS ---
USE_WEBCAM = True    
emotion_model_path = './models/emotion_model.hdf5'
face_cascade_path = './models/haarcascade_frontalface_default.xml'
emotion_labels = get_labels('fer2013')

frame_window = 10
emotion_offsets = (20, 40)
emotion_window = []

# --- 2. LOAD MODELS ---
# face detection model
face_cascade = cv2.CascadeClassifier(face_cascade_path)

# compile=False solves the 'lr' argument ValueError
emotion_classifier = load_model(emotion_model_path, compile=False)

# Get input model shapes
emotion_target_size = emotion_classifier.input_shape[1:3]

# --- 3. VIDEO INITIALIZATION ---
# Using CAP_DSHOW for better stability on Windows systems
if USE_WEBCAM:
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW) 
else:
    cap = cv2.VideoCapture('./demo/dinner.mp4')

if not cap.isOpened():
    print("Error: Could not open video source. Check your camera connection.")
    exit()

cv2.namedWindow('window_frame')

# --- 4. MAIN LOOP ---
while cap.isOpened():
    ret, bgr_image = cap.read()
    if not ret:
        break

    gray_image = cv2.cvtColor(bgr_image, cv2.COLOR_BGR2GRAY)
    rgb_image = cv2.cvtColor(bgr_image, cv2.COLOR_BGR2RGB)

    faces = face_cascade.detectMultiScale(
        gray_image, scaleFactor=1.1, minNeighbors=5,
        minSize=(30, 30), flags=cv2.CASCADE_SCALE_IMAGE
    )

    for face_coordinates in faces:
        x1, x2, y1, y2 = apply_offsets(face_coordinates, emotion_offsets)
        gray_face = gray_image[y1:y2, x1:x2]
        
        try:
            gray_face = cv2.resize(gray_face, (emotion_target_size))
        except Exception:
            continue

        # Preprocessing for the Neural Network
        gray_face = preprocess_input(gray_face, True)
        gray_face = np.expand_dims(gray_face, 0)
        gray_face = np.expand_dims(gray_face, -1)

        # Inference: Predict the emotion
        emotion_prediction = emotion_classifier.predict(gray_face)
        emotion_label_arg = np.argmax(emotion_prediction)
        emotion_text = emotion_labels[emotion_label_arg]
        emotion_window.append(emotion_text)

        if len(emotion_window) > frame_window:
            emotion_window.pop(0)
        
        try:
            emotion_mode = mode(emotion_window)
        except Exception:
            continue

        # Logic for colors
        prob = np.max(emotion_prediction)
        if emotion_text == 'angry':
            color = prob * np.asarray((255, 0, 0))
        elif emotion_text == 'sad':
            color = prob * np.asarray((0, 0, 255))
        elif emotion_text == 'happy':
            color = prob * np.asarray((255, 255, 0))
        elif emotion_text == 'surprise':
            color = prob * np.asarray((0, 255, 255))
        else:
            color = prob * np.asarray((0, 255, 0))

        color = color.astype(int).tolist()

        # Display results on the frame
        draw_bounding_box(face_coordinates, rgb_image, color)
        draw_text(face_coordinates, rgb_image, emotion_mode, color, 0, -45, 1, 1)

    # Show the final frame
    display_frame = cv2.cvtColor(rgb_image, cv2.COLOR_RGB2BGR)
    cv2.imshow('window_frame', display_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()