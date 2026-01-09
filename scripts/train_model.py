"""
Eye Open/Closed Detection - Model Training Script

This script trains a CNN model to classify whether an eye is open or closed.
It loads images from the dataset folder and saves the trained model.

Usage:
    python train_model.py

Dataset Structure:
    dataset/
        open/       (Open eye images)
        closed/     (Closed eye images)
"""

import os
import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Dense, Flatten, Dropout
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import matplotlib.pyplot as plt
from datetime import datetime


class EyeDetectionTrainer:
    """
    Trainer class for eye open/closed detection CNN model.
    """

    def __init__(self, dataset_path='../dataset', model_save_path='../model/eye_model.h5'):
        """
        Initialize the trainer.

        Args:
            dataset_path (str): Path to the dataset directory
            model_save_path (str): Path to save the trained model
        """
        self.dataset_path = dataset_path
        self.model_save_path = model_save_path
        self.img_size = 24
        self.batch_size = 32
        self.epochs = 50
        self.model = None
        self.history = None

    def load_data(self):
        """
        Load and preprocess images from the dataset directory.

        Returns:
            train_generator: ImageDataGenerator for training data
        """
        # Create ImageDataGenerator for training with augmentation
        train_datagen = ImageDataGenerator(
            rescale=1./255,              # Normalize to [0, 1]
            rotation_range=20,           # Random rotation
            width_shift_range=0.2,       # Random width shift
            height_shift_range=0.2,      # Random height shift
            horizontal_flip=True,        # Random flip
            zoom_range=0.2,              # Random zoom
            shear_range=0.2,             # Shear transformation
            fill_mode='nearest'
        )

        # Load training data from directory
        print(f"Loading dataset from: {self.dataset_path}")
        train_generator = train_datagen.flow_from_directory(
            self.dataset_path,
            target_size=(self.img_size, self.img_size),
            batch_size=self.batch_size,
            color_mode='grayscale',
            class_mode='binary',
            shuffle=True,
            seed=42
        )

        print(f"✓ Dataset loaded successfully!")
        print(f"  Total samples: {train_generator.samples}")
        print(f"  Classes: {train_generator.class_indices}")
        print(f"  Image size: {self.img_size}x{self.img_size}")
        print(f"  Batch size: {self.batch_size}\n")

        return train_generator

    def build_model(self):
        """
        Build the CNN model architecture.

        Returns:
            Sequential: The compiled Keras model
        """
        print("Building CNN model...")

        self.model = Sequential([
            # Block 1: Conv + Pool + Dropout
            Conv2D(32, (3, 3), activation='relu',
                   input_shape=(self.img_size, self.img_size, 1)),
            MaxPooling2D((2, 2)),
            Dropout(0.25),

            # Block 2: Conv + Pool + Dropout
            Conv2D(64, (3, 3), activation='relu'),
            MaxPooling2D((2, 2)),
            Dropout(0.25),

            # Block 3: Conv + Pool + Dropout
            Conv2D(128, (3, 3), activation='relu'),
            MaxPooling2D((2, 2)),
            Dropout(0.25),

            # Classification layers
            Flatten(),
            Dense(256, activation='relu'),
            Dropout(0.5),
            Dense(128, activation='relu'),
            Dropout(0.5),
            Dense(1, activation='sigmoid')  # Binary output
        ])

        # Compile the model
        self.model.compile(
            optimizer=Adam(learning_rate=0.001),
            loss='binary_crossentropy',
            metrics=['accuracy']
        )

        print("✓ Model built and compiled successfully!")
        print(f"  Total parameters: {self.model.count_params():,}\n")

        return self.model

    def train(self, train_generator):
        """
        Train the model on the training dataset.

        Args:
            train_generator: ImageDataGenerator for training data

        Returns:
            history: Training history object
        """
        print(f"Starting training for {self.epochs} epochs...")
        print("=" * 60)

        self.history = self.model.fit(
            train_generator,
            epochs=self.epochs,
            steps_per_epoch=train_generator.samples // self.batch_size,
            verbose=1
        )

        print("=" * 60)
        print("✓ Training completed successfully!\n")

        return self.history

    def save_model(self):
        """
        Save the trained model to disk.
        """
        # Create model directory if it doesn't exist
        os.makedirs(os.path.dirname(self.model_save_path), exist_ok=True)

        self.model.save(self.model_save_path)
        file_size_mb = os.path.getsize(self.model_save_path) / (1024 * 1024)

        print(f"✓ Model saved successfully!")
        print(f"  Location: {self.model_save_path}")
        print(f"  File size: {file_size_mb:.2f} MB\n")

    def plot_history(self, save_path=None):
        """
        Plot training history (accuracy and loss).

        Args:
            save_path (str, optional): Path to save the plot
        """
        if self.history is None:
            print("No training history found!")
            return

        fig, axes = plt.subplots(1, 2, figsize=(14, 4))

        # Plot accuracy
        axes[0].plot(self.history.history['accuracy'],
                     label='Training Accuracy', linewidth=2)
        axes[0].set_title('Model Accuracy', fontsize=12, fontweight='bold')
        axes[0].set_xlabel('Epoch')
        axes[0].set_ylabel('Accuracy')
        axes[0].legend()
        axes[0].grid(True, alpha=0.3)

        # Plot loss
        axes[1].plot(self.history.history['loss'],
                     label='Training Loss', linewidth=2, color='orange')
        axes[1].set_title('Model Loss', fontsize=12, fontweight='bold')
        axes[1].set_xlabel('Epoch')
        axes[1].set_ylabel('Loss')
        axes[1].legend()
        axes[1].grid(True, alpha=0.3)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"✓ Plot saved: {save_path}\n")

        plt.show()

    def print_summary(self):
        """
        Print a summary of the training results.
        """
        if self.history is None:
            return

        final_accuracy = self.history.history['accuracy'][-1]
        final_loss = self.history.history['loss'][-1]

        print("\n" + "=" * 60)
        print("TRAINING SUMMARY")
        print("=" * 60)
        print(f"Model: Eye Open/Closed Detection CNN")
        print(f"Training Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Total Epochs: {self.epochs}")
        print(f"Final Accuracy: {final_accuracy:.4f}")
        print(f"Final Loss: {final_loss:.4f}")
        print(f"Model Saved: {self.model_save_path}")
        print("=" * 60 + "\n")


def main():
    """
    Main function to orchestrate the training process.
    """
    print("\n" + "=" * 60)
    print("EYE OPEN/CLOSED DETECTION - CNN TRAINING")
    print("=" * 60 + "\n")

    try:
        # Initialize trainer
        trainer = EyeDetectionTrainer()

        # Load dataset
        train_generator = trainer.load_data()

        # Build model
        trainer.build_model()

        # Train model
        trainer.train(train_generator)

        # Save model
        trainer.save_model()

        # Plot and visualize results
        trainer.plot_history()

        # Print summary
        trainer.print_summary()

        print("✓ All steps completed successfully!")
        print("  Use 'test_image.py' to test on single images.\n")

    except FileNotFoundError:
        print("✗ Error: Dataset directory not found!")
        print(f"  Expected path: {trainer.dataset_path}")
        print("  Please ensure the dataset is organized as:")
        print("    dataset/open/   (Open eye images)")
        print("    dataset/closed/ (Closed eye images)\n")

    except Exception as e:
        print(f"✗ An error occurred: {str(e)}\n")
        raise


if __name__ == '__main__':
    main()
