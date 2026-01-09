"""
Real-time Eye Open/Closed Detection using Webcam

This script captures video from your webcam and performs real-time eye detection
using the trained CNN model. It displays the predictions with confidence scores.

Usage:
    python scripts/webcam_test.py

Requirements:
    - Trained model at model/eye_model.h5
    - OpenCV, TensorFlow installed
    - Webcam connected to the computer

Controls:
    - Press 'q' to quit
    - Press 's' to save a screenshot
"""

import cv2
import numpy as np
import tensorflow as tf
from tensorflow import keras
import os
from datetime import datetime


class WebcamEyeDetector:
    """
    Real-time eye open/closed detection using webcam feed.
    """

    def __init__(self, model_path='model/eye_model.h5'):
        """
        Initialize the webcam detector.

        Args:
            model_path (str): Path to the trained model
        """
        self.model_path = model_path
        self.model = None
        self.img_size = 24
        self.cap = None
        self.confidence_threshold = 0.5

        # Load the model
        self.load_model()

    def load_model(self):
        """
        Load the trained model from disk.
        """
        if not os.path.exists(self.model_path):
            raise FileNotFoundError(
                f"Model not found at: {self.model_path}\n"
                f"Please train the model first using: python scripts/train_model.py"
            )

        print(f"Loading model from: {self.model_path}")
        self.model = keras.models.load_model(self.model_path)
        print("✓ Model loaded successfully!\n")

    def initialize_webcam(self, camera_id=0):
        """
        Initialize the webcam.

        Args:
            camera_id (int): Camera ID (0 for default)
        """
        print(f"Initializing webcam (Camera ID: {camera_id})...")
        self.cap = cv2.VideoCapture(camera_id)

        if not self.cap.isOpened():
            raise RuntimeError("Failed to open webcam!")

        # Set camera properties
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        self.cap.set(cv2.CAP_PROP_FPS, 30)

        print("✓ Webcam initialized successfully!\n")

    def preprocess_frame(self, frame):
        """
        Preprocess a frame for prediction.

        Args:
            frame (np.ndarray): Input frame from webcam

        Returns:
            np.ndarray: Preprocessed frame for model input
        """
        # Convert to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Resize to model input size
        resized = cv2.resize(gray, (self.img_size, self.img_size))

        # Normalize
        normalized = resized.astype('float32') / 255.0

        # Add channel dimension
        normalized = np.expand_dims(normalized, axis=-1)

        # Add batch dimension
        input_data = np.expand_dims(normalized, axis=0)

        return input_data, resized

    def predict_eye_state(self, input_data):
        """
        Predict eye state from preprocessed frame.

        Args:
            input_data (np.ndarray): Preprocessed frame

        Returns:
            tuple: (label, confidence)
        """
        prediction = self.model.predict(input_data, verbose=0)[0][0]

        is_open = prediction > self.confidence_threshold
        label = 'OPEN' if is_open else 'CLOSED'
        confidence = prediction if is_open else (1 - prediction)

        return label, confidence, prediction

    def draw_prediction(self, frame, label, confidence):
        """
        Draw prediction on the frame.

        Args:
            frame (np.ndarray): Input frame
            label (str): Predicted label
            confidence (float): Confidence score

        Returns:
            np.ndarray: Frame with drawn predictions
        """
        height, width = frame.shape[:2]

        # Draw background rectangle for text
        cv2.rectangle(frame, (10, 10), (400, 100), (0, 0, 0), -1)

        # Choose color based on prediction
        color = (0, 255, 0) if label == 'OPEN' else (0, 0, 255)

        # Draw prediction text
        cv2.putText(
            frame,
            f'Eye Status: {label}',
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.5,
            color,
            2
        )

        # Draw confidence text
        cv2.putText(
            frame,
            f'Confidence: {confidence:.2%}',
            (20, 90),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            color,
            2
        )

        # Draw FPS (optional - add counter for FPS calculation)
        cv2.putText(
            frame,
            'Press q to quit | s to save',
            (10, height - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            1
        )

        return frame

    def save_screenshot(self, frame, label, confidence):
        """
        Save a screenshot with predictions.

        Args:
            frame (np.ndarray): Frame to save
            label (str): Predicted label
            confidence (float): Confidence score
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"eye_detection_{label}_{timestamp}.jpg"

        cv2.imwrite(filename, frame)
        print(f"✓ Screenshot saved: {filename}")

    def run(self):
        """
        Run the real-time eye detection.
        """
        print("=" * 60)
        print("REAL-TIME EYE OPEN/CLOSED DETECTION")
        print("=" * 60)
        print("\nControls:")
        print("  q - Quit")
        print("  s - Save screenshot")
        print("\nStarting webcam feed...\n")

        try:
            self.initialize_webcam()

            frame_count = 0
            while True:
                ret, frame = self.cap.read()

                if not ret:
                    print("Failed to read frame from webcam!")
                    break

                frame_count += 1

                # Flip frame for mirror effect
                frame = cv2.flip(frame, 1)

                # Preprocess frame
                input_data, resized = self.preprocess_frame(frame)

                # Make prediction
                label, confidence, raw_pred = self.predict_eye_state(input_data)

                # Draw prediction on frame
                frame_with_pred = self.draw_prediction(frame, label, confidence)

                # Display frame
                cv2.imshow('Eye Open/Closed Detection', frame_with_pred)

                # Handle key press
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    print("\n✓ Exiting...")
                    break
                elif key == ord('s'):
                    self.save_screenshot(frame_with_pred, label, confidence)

                # Print stats every 30 frames
                if frame_count % 30 == 0:
                    print(f"Frame {frame_count}: Eye is {label} "
                          f"(Confidence: {confidence:.2%})")

        except KeyboardInterrupt:
            print("\n\n✓ Interrupted by user")

        except Exception as e:
            print(f"✗ Error: {str(e)}")
            raise

        finally:
            # Cleanup
            if self.cap:
                self.cap.release()
            cv2.destroyAllWindows()
            print("✓ Webcam closed\n")

    def run_with_face_detection(self):
        """
        Run with face detection to locate eyes (advanced version).
        Uses Haar Cascade for face and eye detection.
        """
        # Load Haar cascades
        face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        eye_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_eye.xml'
        )

        print("=" * 60)
        print("REAL-TIME EYE DETECTION (WITH FACE DETECTION)")
        print("=" * 60)
        print("\nControls:")
        print("  q - Quit")
        print("  s - Save screenshot")
        print("\nStarting webcam feed...\n")

        try:
            self.initialize_webcam()

            frame_count = 0
            while True:
                ret, frame = self.cap.read()

                if not ret:
                    print("Failed to read frame from webcam!")
                    break

                frame_count += 1
                frame = cv2.flip(frame, 1)
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

                # Detect faces
                faces = face_cascade.detectMultiScale(gray, 1.3, 5)

                for (x, y, w, h) in faces:
                    # Draw face rectangle
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

                    roi_gray = gray[y:y + h, x:x + w]
                    roi_color = frame[y:y + h, x:x + w]

                    # Detect eyes in face
                    eyes = eye_cascade.detectMultiScale(roi_gray)

                    for idx, (ex, ey, ew, eh) in enumerate(eyes):
                        eye_region = roi_gray[ey:ey + eh, ex:ex + ew]

                        # Preprocess eye region
                        input_data, _ = self.preprocess_frame(
                            cv2.cvtColor(eye_region, cv2.COLOR_GRAY2BGR)
                        )

                        # Predict
                        label, confidence, _ = self.predict_eye_state(input_data)

                        # Draw on frame
                        color = (0, 255, 0) if label == 'OPEN' else (0, 0, 255)
                        cv2.rectangle(
                            roi_color, (ex, ey), (ex + ew, ey + eh), color, 2
                        )
                        cv2.putText(
                            roi_color,
                            f'{label} ({confidence:.0%})',
                            (ex, ey - 5),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.5,
                            color,
                            1
                        )

                # Display
                cv2.imshow('Eye Detection with Face Detection', frame)

                # Handle key press
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    print("\n✓ Exiting...")
                    break
                elif key == ord('s'):
                    self.save_screenshot(frame, 'detection', 0.5)

                if frame_count % 30 == 0:
                    print(f"Frame {frame_count} processed")

        except KeyboardInterrupt:
            print("\n\n✓ Interrupted by user")

        except Exception as e:
            print(f"✗ Error: {str(e)}")
            raise

        finally:
            if self.cap:
                self.cap.release()
            cv2.destroyAllWindows()
            print("✓ Webcam closed\n")


def main():
    """
    Main function to run webcam detection.
    """
    import argparse

    parser = argparse.ArgumentParser(
        description='Real-time Eye Open/Closed Detection using Webcam'
    )
    parser.add_argument(
        '--camera',
        type=int,
        default=0,
        help='Camera ID (default: 0)'
    )
    parser.add_argument(
        '--with-face-detection',
        action='store_true',
        help='Enable face detection for eye localization'
    )

    args = parser.parse_args()

    try:
        detector = WebcamEyeDetector()

        if args.with_face_detection:
            detector.run_with_face_detection()
        else:
            detector.run()

    except FileNotFoundError as e:
        print(f"✗ Error: {str(e)}\n")
        print("Please train the model first:")
        print("  python scripts/train_model.py\n")

    except Exception as e:
        print(f"✗ An error occurred: {str(e)}\n")
        raise


if __name__ == '__main__':
    main()
