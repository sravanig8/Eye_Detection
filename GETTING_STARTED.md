# 🚀 Getting Started Guide

## Eye Open/Closed Detection - Step-by-Step Setup

This guide will help you set up and run the entire project from scratch.

---

## ⏱️ Estimated Time: 30-45 minutes

### Prerequisites:
- Python 3.8 or higher installed
- ~2 GB free disk space (for dataset)
- ~500 MB for dependencies
- Internet connection (to download dataset)

---

## 📋 Step 1: Download the Project

### Option A: Using Git
```bash
git clone https://github.com/yourusername/Eye-Detection.git
cd Eye-Detection
```

### Option B: Download ZIP
1. Click "Code" → "Download ZIP"
2. Extract the ZIP file
3. Open terminal in the extracted folder

---

## 🔧 Step 2: Set Up Python Environment

### Create Virtual Environment

**On Windows:**
```bash
python -m venv env
env\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv env
source env/bin/activate
```

After activation, you should see `(env)` in your terminal.

---

## 📦 Step 3: Install Dependencies

```bash
# Upgrade pip first (optional but recommended)
pip install --upgrade pip

# Install all required packages
pip install -r requirements.txt
```

**What gets installed:**
- TensorFlow 2.10+ (Deep Learning)
- NumPy (Numerical Computing)
- OpenCV (Image Processing)
- Matplotlib (Visualization)
- Jupyter (Interactive Notebook)

**Installation time:** 5-10 minutes depending on internet speed

---

## 📥 Step 4: Download the Dataset

### Method 1: Using Kaggle API (Recommended)

```bash
# Install Kaggle CLI
pip install kaggle

# Create Kaggle API token
# 1. Go to https://www.kaggle.com/settings/account
# 2. Click "Create New API Token"
# 3. Save the kaggle.json file to ~/.kaggle/

# Download dataset
kaggle datasets download -d lpaguardia/eyelid-eyes-image-dataset

# Extract dataset
unzip eyelid-eyes-image-dataset.zip -d dataset/
```

### Method 2: Manual Download

1. Visit: [Kaggle Datasets](https://www.kaggle.com/datasets)
2. Search for "eye open closed" or "eyelid eyes"
3. Download the dataset (ZIP file)
4. Extract to the `dataset/` folder

### Organize the Dataset

After extraction, your dataset should look like:

```
dataset/
├── open/
│   ├── image_001.jpg
│   ├── image_002.jpg
│   ├── ... (hundreds of open eye images)
│   └── image_999.jpg
│
└── closed/
    ├── image_001.jpg
    ├── image_002.jpg
    ├── ... (hundreds of closed eye images)
    └── image_999.jpg
```

**Verify the structure:**
```bash
# On Windows
dir dataset\
dir dataset\open\
dir dataset\closed\

# On macOS/Linux
ls -la dataset/
ls -la dataset/open/
ls -la dataset/closed/
```

---

## 🎓 Step 5: Choose Your Learning Path

### Path A: Interactive Learning (Recommended for Beginners)

1. Start Jupyter Notebook:
```bash
jupyter notebook
```

2. Open `notebooks/eye_detection.ipynb` in the browser

3. Run cells sequentially and read explanations

4. Learn about:
   - Data loading and preprocessing
   - CNN architecture
   - Model training
   - Visualization

**Time:** 20-30 minutes to run through

---

### Path B: Script-Based Training (Recommended for Production)

1. Train the model:
```bash
python scripts/train_model.py
```

2. Wait for training to complete (5-15 minutes)

3. See output:
```
============================================================
EYE OPEN/CLOSED DETECTION - CNN TRAINING
============================================================

Loading dataset from: ../dataset
✓ Dataset loaded successfully!
  Total samples: 2000
  Classes: {'closed': 0, 'open': 1}

Building CNN model...
✓ Model built and compiled successfully!

Starting training for 50 epochs...
Epoch 1/50
...
Epoch 50/50
✓ Training completed successfully!

[Accuracy and Loss plots appear]

✓ Model saved successfully!
  Location: ../model/eye_model.h5
  File size: 5.34 MB
```

---

## 🧪 Step 6: Test the Model

### Test on Sample Image

```bash
# Test on an open eye
python scripts/test_image.py sample_images/open_eye.jpg

# Test on a closed eye
python scripts/test_image.py sample_images/closed_eye.jpg

# Test on your own image
python scripts/test_image.py path/to/your/image.jpg
```

### Expected Output

```
============================================================
EYE OPEN/CLOSED DETECTION - SINGLE IMAGE TEST
============================================================

Loading model from: ../model/eye_model.h5
✓ Model loaded successfully!

Loading image from: sample_images/open_eye.jpg
✓ Image preprocessed successfully!
  Original size: (100, 100)
  Input size: (1, 24, 24, 1)

Making prediction...
============================================================
PREDICTION RESULTS
============================================================
Image: sample_images/open_eye.jpg
Prediction: Eye is Open
Confidence: 95.67%
Raw prediction value: 0.9567
============================================================

[Image visualization appears with title "Eye Status: Open"]
```

---

## 📚 Step 7: Explore the Code

### Recommended Reading Order

1. **README.md** - Understand the project
2. **notebooks/eye_detection.ipynb** - Learn the pipeline
3. **scripts/train_model.py** - Study training implementation
4. **scripts/test_image.py** - Understand prediction
5. **dataset/README.md** - Learn about data

### Key Files to Understand

- **`train_model.py`**: Complete training pipeline
  - `load_data()`: Image loading
  - `build_model()`: CNN architecture
  - `train()`: Training loop
  - `save_model()`: Model persistence

- **`test_image.py`**: Prediction on new images
  - `load_model()`: Load trained weights
  - `load_and_preprocess_image()`: Image preparation
  - `predict()`: Get predictions
  - `visualize_result()`: Display results

---

## 🎯 Troubleshooting

### Problem: "ModuleNotFoundError: No module named 'tensorflow'"

**Solution:**
```bash
pip install --upgrade tensorflow
```

### Problem: "FileNotFoundError: Dataset directory not found"

**Solution:**
1. Check dataset folder exists: `dataset/open/` and `dataset/closed/`
2. Verify images are in correct subfolders
3. Run `python scripts/train_model.py` from project root directory

### Problem: "CUDA/GPU not detected"

**Solution:**
- Not a problem! GPU is optional
- Model will train on CPU (slower but still works)
- Add this to check:
```python
import tensorflow as tf
print(tf.config.list_physical_devices('GPU'))
```

### Problem: Out of Memory during training

**Solution:**
```bash
# Modify in train_model.py
trainer.batch_size = 16  # Reduce from 32
trainer.epochs = 30      # Reduce from 50
```

### Problem: Images showing as black/empty

**Solution:**
- Check image format (should be JPG, PNG)
- Verify images are valid and not corrupted
- Try with sample images first

---

## 💻 System Requirements

### Minimum (Works but Slow)
- Python 3.8
- 4 GB RAM
- CPU with 2+ cores
- Training: 20-30 minutes

### Recommended
- Python 3.9+
- 8 GB RAM
- NVIDIA GPU (CUDA-capable)
- Training: 5-10 minutes

### Optimal
- Python 3.10+
- 16 GB RAM
- NVIDIA GPU with 4GB+ VRAM
- Training: 2-5 minutes

---

## 📊 Training Timeline

**Typical Training Session:**

```
00:00 - Start training script
00:30 - Dataset loaded, model built
00:45 - Epoch 1 complete
05:00 - Epoch 10 complete (~50% done)
08:30 - Epoch 25 complete (halfway through)
12:00 - Epoch 40 complete
15:00 - Epoch 50 complete (DONE!)
15:30 - Plots displayed, model saved
```

---

## ✅ Checklist

After each step, verify:

- [ ] Step 1: Project files downloaded
- [ ] Step 2: Python environment activated (`(env)` visible)
- [ ] Step 3: All packages installed (check with `pip list`)
- [ ] Step 4: Dataset folder has `open/` and `closed/` subfolders
- [ ] Step 5: Can open Jupyter or run scripts
- [ ] Step 6: Model training completes without errors
- [ ] Step 7: Can run test_image.py successfully

---

## 🎓 Next Learning Steps

After getting started:

1. **Modify the model**
   - Change layer sizes
   - Add/remove layers
   - Adjust hyperparameters

2. **Explore the data**
   - Visualize more samples
   - Check class balance
   - Analyze failures

3. **Improve accuracy**
   - Experiment with data augmentation
   - Try different optimizers
   - Adjust learning rates

4. **Deploy the model**
   - Create a Flask/Streamlit web app
   - Build real-time webcam detection
   - Package as executable

---

## 🚀 Quick Reference Commands

```bash
# Activate environment
env\Scripts\activate                    # Windows
source env/bin/activate                # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Train model
python scripts/train_model.py

# Test image
python scripts/test_image.py image.jpg

# Start Jupyter
jupyter notebook

# Deactivate environment
deactivate
```

---

## 📞 Getting Help

1. **Check README.md** for detailed information
2. **Look at code comments** for explanations
3. **Read dataset/README.md** for data questions
4. **Check troubleshooting** section above
5. **Visit Kaggle** for dataset questions

---

## 🎉 Success Indicators

You'll know everything is working when:

✅ Dataset loads successfully
✅ Model trains without errors
✅ Accuracy plot shows improvement over epochs
✅ Model saves to `model/eye_model.h5`
✅ Can make predictions on test images
✅ Results match expected outputs

---

**You're all set! Happy learning! 🚀**

For questions, refer to the main README.md or check the code comments.
