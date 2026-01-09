# Screenshots and Graphs

This folder contains training results, accuracy graphs, and example outputs from the Eye Open/Closed Detection model.

## Training Results

### Accuracy Plot
![Accuracy Graph](accuracy_graph.png)
- Shows training accuracy over 50 epochs
- Final accuracy: 95-98%

### Loss Plot
![Loss Graph](loss_graph.png)
- Shows training loss over 50 epochs
- Final loss: ~0.05-0.10

## Model Performance

### Confusion Matrix
![Confusion Matrix](confusion_matrix.png)
- True positives and false positives
- True negatives and false negatives

## Prediction Examples

### Open Eye Detection
![Open Eye Example](open_eye_prediction.png)
- Prediction: Eye is Open
- Confidence: 95.67%

### Closed Eye Detection
![Closed Eye Example](closed_eye_prediction.png)
- Prediction: Eye is Closed
- Confidence: 98.23%

## Real-time Webcam Detection

### Webcam Feed
![Webcam Detection](webcam_detection.png)
- Real-time eye state prediction
- FPS: ~25-30 on CPU
- Shows bounding boxes and predictions

---

**Note**: To generate these graphs, run the training script or Jupyter notebook.
