# 🔧 Configuration Guide

## Eye Open/Closed Detection - Hyperparameter Tuning

This guide explains all configurable parameters and how to adjust them for your specific use case.

---

## 📊 Hyperparameters Overview

### Training Hyperparameters

| Parameter | Current Value | Range | Impact |
|-----------|---------------|-------|--------|
| `EPOCHS` | 50 | 20-200 | More epochs = better accuracy (but slower) |
| `BATCH_SIZE` | 32 | 8-128 | Smaller batch = longer training, better memory |
| `LEARNING_RATE` | 0.001 | 0.0001-0.01 | Lower = slower, more stable |
| `IMG_SIZE` | 24 | 24-256 | Larger = more detail, slower inference |
| `DROPOUT_RATE` | 0.25-0.5 | 0.0-0.8 | Higher = less overfitting, less learning |

### Model Architecture Parameters

| Parameter | Current Value | Options |
|-----------|---------------|---------|
| Conv1 Filters | 32 | 16-64 |
| Conv2 Filters | 64 | 32-128 |
| Conv3 Filters | 128 | 64-256 |
| Dense Layers | 2 | 1-4 |
| Dense Units | 256, 128 | 64-512 |

### Data Augmentation Parameters

| Parameter | Current Value | Range |
|-----------|---------------|-------|
| Rotation | 20° | 0-45° |
| Width Shift | 20% | 0-50% |
| Height Shift | 20% | 0-50% |
| Zoom | 20% | 0-50% |
| Horizontal Flip | Yes | True/False |

---

## 🔨 How to Modify Parameters

### Method 1: Modify train_model.py

**Location:** `scripts/train_model.py` (lines 26-30)

```python
class EyeDetectionTrainer:
    def __init__(self, ...):
        self.img_size = 24         # Image size (keep at 24)
        self.batch_size = 32       # Change this
        self.epochs = 50           # Change this
        self.model = None
        self.history = None
```

**Example - Faster Training:**
```python
trainer = EyeDetectionTrainer()
trainer.epochs = 30        # Reduce from 50
trainer.batch_size = 64    # Increase from 32
```

**Example - Better Accuracy:**
```python
trainer = EyeDetectionTrainer()
trainer.epochs = 100       # Increase from 50
trainer.batch_size = 16    # Reduce from 32
```

---

### Method 2: Modify in Jupyter Notebook

**Location:** `notebooks/eye_detection.ipynb` (Cell: "Step 2")

```python
EPOCHS = 50          # Change this
BATCH_SIZE = 32      # Change this
IMG_SIZE = 24        # Don't change this
```

---

## 📈 Configuration Presets

### Preset 1: Fast Training (5-10 minutes on CPU)
**Best for:** Quick testing, limited resources

```python
EPOCHS = 20
BATCH_SIZE = 64
learning_rate = 0.001
```

**Expected Results:**
- Accuracy: 85-92%
- Training Time: 5-10 min
- Memory: ~2 GB

---

### Preset 2: Balanced (10-15 minutes on CPU)
**Best for:** General use, good accuracy

```python
EPOCHS = 50
BATCH_SIZE = 32
learning_rate = 0.001
```

**Expected Results:**
- Accuracy: 92-96%
- Training Time: 10-15 min
- Memory: ~3 GB

---

### Preset 3: High Accuracy (15-30 minutes on CPU)
**Best for:** Production, best accuracy

```python
EPOCHS = 100
BATCH_SIZE = 16
learning_rate = 0.0005
```

**Expected Results:**
- Accuracy: 95-98%
- Training Time: 15-30 min
- Memory: ~4 GB

---

### Preset 4: Deep Network (Better Features)
**Best for:** Complex eye variations

```python
# Add more Conv2D layers
Conv2D(32, (3, 3), activation='relu')
MaxPooling2D((2, 2))
Conv2D(64, (3, 3), activation='relu')
MaxPooling2D((2, 2))
Conv2D(128, (3, 3), activation='relu')
MaxPooling2D((2, 2))
Conv2D(256, (3, 3), activation='relu')  # Add this
MaxPooling2D((2, 2))
```

---

## 🎯 Optimization Strategies

### If Accuracy is Too Low (<85%)

1. **Increase Training:**
   ```python
   trainer.epochs = 100  # Increase from 50
   ```

2. **Increase Data Augmentation:**
   ```python
   train_datagen = ImageDataGenerator(
       rescale=1./255,
       rotation_range=30,      # Increase
       width_shift_range=0.3,  # Increase
       height_shift_range=0.3, # Increase
       zoom_range=0.3          # Increase
   )
   ```

3. **Adjust Learning Rate:**
   ```python
   optimizer=Adam(learning_rate=0.0005)  # Decrease
   ```

4. **Add More Layers:**
   - Increase Conv2D filters
   - Add additional Dense layer

---

### If Training is Too Slow

1. **Reduce Batch Size:**
   ```python
   trainer.batch_size = 64  # Increase from 32
   ```

2. **Reduce Epochs:**
   ```python
   trainer.epochs = 30  # Reduce from 50
   ```

3. **Use GPU:**
   ```python
   # Check if GPU is available
   import tensorflow as tf
   print(tf.config.list_physical_devices('GPU'))
   ```

4. **Reduce Image Size:**
   ```python
   trainer.img_size = 16  # Reduce from 24 (not recommended)
   ```

---

### If Overfitting (High Training Accuracy, Low Test Accuracy)

1. **Increase Dropout:**
   ```python
   Dropout(0.5)  # Increase from 0.25
   ```

2. **Use L2 Regularization:**
   ```python
   from tensorflow.keras.regularizers import l2
   Dense(256, activation='relu', kernel_regularizer=l2(0.001))
   ```

3. **Add Data Augmentation:**
   ```python
   train_datagen = ImageDataGenerator(
       rescale=1./255,
       rotation_range=30,
       width_shift_range=0.3,
       height_shift_range=0.3,
       zoom_range=0.3,
       shear_range=0.3
   )
   ```

4. **Reduce Model Complexity:**
   ```python
   # Remove a Conv2D block
   # Reduce Dense units
   ```

---

### If Underfitting (Low Training Accuracy)

1. **Increase Model Capacity:**
   ```python
   Conv2D(64, (3, 3), activation='relu')  # Increase filters
   ```

2. **Decrease Dropout:**
   ```python
   Dropout(0.1)  # Reduce from 0.25
   ```

3. **Increase Learning Rate:**
   ```python
   optimizer=Adam(learning_rate=0.01)  # Increase from 0.001
   ```

4. **Add More Layers:**
   - Add additional Conv2D block
   - Add additional Dense layer

---

## 🔍 Monitoring Training

### Add Validation Split (Notebook Only)

```python
# Modify in eye_detection.ipynb
train_generator, val_generator = train_datagen.flow_from_directory(
    ...
    subset='training'  # Add this line
)
```

### Log Custom Metrics

```python
# Add to callbacks
from tensorflow.keras.callbacks import TensorBoard

tensorboard_callback = TensorBoard(
    log_dir='./logs',
    histogram_freq=1
)

model.fit(
    train_generator,
    epochs=EPOCHS,
    callbacks=[tensorboard_callback]
)
```

---

## 🎨 Advanced Configurations

### Custom Optimizer

```python
from tensorflow.keras.optimizers import SGD, RMSprop

# SGD with momentum
optimizer = SGD(learning_rate=0.001, momentum=0.9)

# RMSprop
optimizer = RMSprop(learning_rate=0.001)

# Adam (current)
optimizer = Adam(learning_rate=0.001)
```

### Custom Loss Function

```python
# For imbalanced data
from tensorflow.keras.losses import BinaryCrossentropy

loss = BinaryCrossentropy(from_logits=False)

# Focal Loss (for hard examples)
# Define custom loss or use tf_addons
```

### Learning Rate Scheduling

```python
from tensorflow.keras.callbacks import ReduceLROnPlateau

reduce_lr = ReduceLROnPlateau(
    monitor='loss',
    factor=0.5,
    patience=5,
    min_lr=0.00001
)

model.fit(
    train_generator,
    epochs=EPOCHS,
    callbacks=[reduce_lr]
)
```

---

## 📋 Configuration Checklist

Before training, verify:

- [ ] Dataset is in correct folders (dataset/open/ and dataset/closed/)
- [ ] Python dependencies installed (`pip install -r requirements.txt`)
- [ ] Sufficient disk space (~1-2 GB)
- [ ] Sufficient RAM (8 GB recommended, 4 GB minimum)
- [ ] GPU available (optional but helpful)
- [ ] Batch size fits in memory
- [ ] Image paths are correct
- [ ] Epochs number is appropriate

---

## 💾 Saving Different Configurations

### Save Configuration as JSON

```python
import json

config = {
    "epochs": 50,
    "batch_size": 32,
    "learning_rate": 0.001,
    "img_size": 24,
    "data_augmentation": {
        "rotation_range": 20,
        "width_shift_range": 0.2,
        "height_shift_range": 0.2
    }
}

with open('config.json', 'w') as f:
    json.dump(config, f, indent=4)
```

### Load Configuration

```python
import json

with open('config.json', 'r') as f:
    config = json.load(f)

trainer.epochs = config['epochs']
trainer.batch_size = config['batch_size']
```

---

## 🧪 Testing Different Configurations

### Experiment Tracking

```python
import datetime

experiments = []

for epochs in [30, 50, 100]:
    for batch_size in [16, 32, 64]:
        trainer = EyeDetectionTrainer()
        trainer.epochs = epochs
        trainer.batch_size = batch_size
        
        start_time = datetime.datetime.now()
        history = trainer.train(train_generator)
        end_time = datetime.datetime.now()
        
        experiments.append({
            'epochs': epochs,
            'batch_size': batch_size,
            'accuracy': history.history['accuracy'][-1],
            'loss': history.history['loss'][-1],
            'time': (end_time - start_time).total_seconds()
        })

# Print results
for exp in experiments:
    print(f"Epochs: {exp['epochs']}, Batch: {exp['batch_size']}, "
          f"Accuracy: {exp['accuracy']:.4f}, Time: {exp['time']:.1f}s")
```

---

## 🎯 Recommended Starting Values

For different scenarios:

| Scenario | Epochs | Batch | LR | Dropout |
|----------|--------|-------|----|---------:|
| Testing | 10 | 64 | 0.001 | 0.1 |
| Learning | 30 | 32 | 0.001 | 0.25 |
| Production | 50+ | 16-32 | 0.0005 | 0.3-0.5 |
| High Accuracy | 100+ | 8-16 | 0.0001 | 0.5 |

---

## 📚 Further Reading

- TensorFlow Documentation: https://www.tensorflow.org/
- Keras API: https://keras.io/
- Deep Learning Best Practices: https://cs231n.stanford.edu/

---

**Remember**: Start with default values, then adjust one parameter at a time to understand its impact!
