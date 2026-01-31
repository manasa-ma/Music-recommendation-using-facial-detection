import numpy as np
import cv2  # Use OpenCV instead of the old scipy.misc

def preprocess_input(x, v2=True):
    """Function to convert image array into float-32 bit array"""
    x = x.astype('float32')
    x = x / 255.0
    if v2:
        x = x - 0.5
        x = x * 2.0
    return x

def _imread(image_name):
    """Function to load image array using OpenCV"""
    return cv2.imread(image_name)

def _imresize(image_array, size):
    """Function to resize the image array using OpenCV"""
    # Note: OpenCV uses (width, height). 
    # If your code passes (height, width), this handles the swap.
    return cv2.resize(image_array, (size[1], size[0]), interpolation=cv2.INTER_AREA)

def to_categorical(integer_classes, num_classes=2):
    integer_classes = np.asarray(integer_classes, dtype='int')
    num_samples = integer_classes.shape[0]
    categorical = np.zeros((num_samples, num_classes))
    categorical[np.arange(num_samples), integer_classes] = 1
    return categorical