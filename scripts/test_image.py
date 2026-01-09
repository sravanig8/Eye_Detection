"""
Eye Open/Closed Detection - Single Image Test Script

This script loads a trained model and predicts whether an eye is open or closed
from a single grayscale image.

Usage:
    python test_image.py <image_path>
    Example: python test_image.py ../sample_images/open_eye.jpg
"""

import os
import sys
import cv2
import numpy as np
import tensorflow as tf
from tensorflow import keras


class EyeDetectionPredictor:
    """
    Predictor class for eye open/closed detection using a trained CNN model.
    """

    def __init__(self, model_path='../model/eye_model.h5'):
        """
        Initialize the predictor by loading the trained model.

        Args:
            model_path (str): Path to the trained model file
        """
        self.model_path = model_path
        self.model = None
        self.img_size = 24

        # Load the model
        self.load_model()

    def load_model(self):
        """
        Load the trained model from disk.
        """
        if not os.path.exists(self.model_path):
            raise FileNotFoundError(f"Model not found at: {self.model_path}")

        print(f"Loading model from: {self.model_path}")
        self.model = keras.models.load_model(self.model_path)
        print("✓ Model loaded successfully!\n")

    def load_and_preprocess_image(self, image_path):
        """
        Load and preprocess a single image for prediction.

        Args:
            image_path (str): Path to the input image

        Returns:
            tuple: (preprocessed_image, original_image)
        """
        if not os.path.exists(image_path):
            raise FileNotFoundError(f"Image not found at: {image_path}")

        # Read image in grayscale
        print(f"Loading image from: {image_path}")
        image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

        if image is None:
            raise ValueError(f"Failed to load image: {image_path}")

        # Store original image for display
        original_image = image.copy()
        original_size = image.shape

        # Resize to model input size
        image = cv2.resize(image, (self.img_size, self.img_size))

        # Normalize to [0, 1]
        image = image.astype('float32') / 255.0

        # Add channel dimension: (24, 24) -> (24, 24, 1)
        image = np.expand_dims(image, axis=-1)

        # Add batch dimension: (24, 24, 1) -> (1, 24, 24, 1)
        image = np.expand_dims(image, axis=0)

        print(f"✓ Image preprocessed successfully!")
        print(f"  Original size: {original_size}")
        print(f"  Input size: {image.shape}\n")

        return image, original_image

    def predict(self, image_array):
        """
        Make a prediction on the preprocessed image.

        Args:
            image_array (np.ndarray): Preprocessed image array

        Returns:
            tuple: (prediction_value, prediction_label, confidence)
        """
        print("Making prediction...")

        # Get prediction
        prediction = self.model.predict(image_array, verbose=0)[0][0]

        # Convert prediction to label
        # prediction > 0.5 => Open Eye (1)
        # prediction <= 0.5 => Closed Eye (0)
        is_open = prediction > 0.5
        label = 'Open' if is_open else 'Closed'
        confidence = prediction if is_open else (1 - prediction)

        return prediction, label, confidence

    def visualize_result(self, original_image, label, confidence):
        """
        Display the result with visualization.

        Args:
            original_image (np.ndarray): Original image
            label (str): Predicted label ('Open' or 'Closed')
            confidence (float): Confidence score
        """
        try:
            import matplotlib.pyplot as plt

            # Create figure
            fig, ax = plt.subplots(1, 1, figsize=(8, 6))

            # Display image
            ax.imshow(original_image, cmap='gray')
            ax.axis('off')

            # Add title with prediction
            color = 'green' if label == 'Open' else 'red'
            title = f'Eye Status: {label}\nConfidence: {confidence:.2%}'
            ax.set_title(title, fontsize=14, fontweight='bold', color=color)

            plt.tight_layout()
            plt.show()

        except Exception as e:
            print(f"Could not display visualization: {str(e)}")


def predict_single_image(image_path):
    """
    Predict eye status for a single image.

    Args:
        image_path (str): Path to the input image
    """
    print("=" * 60)
    print("EYE OPEN/CLOSED DETECTION - SINGLE IMAGE TEST")
    print("=" * 60 + "\n")

    try:
        # Initialize predictor
        predictor = EyeDetectionPredictor()

        # Load and preprocess image
        image_array, original_image = predictor.load_and_preprocess_image(
            image_path)

        # Make prediction
        prediction_value, label, confidence = predictor.predict(image_array)

        # Print results
        print("=" * 60)
        print("PREDICTION RESULTS")
        print("=" * 60)
        print(f"Image: {image_path}")
        print(f"Prediction: Eye is {label}")
        print(f"Confidence: {confidence:.2%}")
        print(f"Raw prediction value: {prediction_value:.4f}")
        print("=" * 60 + "\n")

        # Visualize result
        predictor.visualize_result(original_image, label, confidence)

        return label, confidence

    except FileNotFoundError as e:
        print(f"✗ Error: {str(e)}\n")
        print("Please check:")
        print("1. The model path is correct")
        print("2. The image path is correct")
        print("3. Train the model first using train_model.py\n")
        return None, None

    except Exception as e:
        print(f"✗ An error occurred: {str(e)}\n")
        raise


def main():
    """
    Main function - handles command line arguments and prediction.
    """
    if len(sys.argv) < 2:
        # Default test image paths
        default_paths = [
            '../sample_images/open_eye.jpg',
            '../sample_images/closed_eye.jpg'
        ]

        print("Usage: python test_image.py <image_path>")
        print(f"Example: python test_image.py {default_paths[0]}\n")

        # Try to run with default sample images if they exist
        for sample_path in default_paths:
            if os.path.exists(sample_path):
                print(f"Found sample image: {sample_path}")
                predict_single_image(sample_path)
            else:
                print(f"Sample image not found: {sample_path}")

        if not any(os.path.exists(p) for p in default_paths):
            print("\n✗ Please provide an image path as argument:")
            print(f"   python test_image.py <image_path>\n")

    else:
        # Use provided image path
        image_path = sys.argv[1]
        predict_single_image(image_path)


if __name__ == '__main__':
    main()
