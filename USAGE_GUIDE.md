# Usage Guide

## Quick Start

### Method 1: Using the Launcher Script (Recommended)
```bash
cd yolocarqr
./run_app.sh
```

### Method 2: Manual Activation
```bash
cd yolocarqr
source venv/bin/activate
streamlit run app.py
```

## Application Interface

### Main Screen
- **Left Column**: Original uploaded image
- **Right Column**: Processed image with detection results

### Sidebar Controls
- **Confidence Threshold**: Adjust detection sensitivity (0.0 to 1.0)
  - Lower values detect more objects but may include false positives
  - Higher values are more selective but may miss some detections

### Detection Results
The application will display:
1. **Bounding Boxes**: Green for cars, Blue for license plates
2. **Labels**: Vehicle type and color, license plate text
3. **Detection Details**: Expandable sections with confidence scores

## Supported Image Formats
- JPG/JPEG
- PNG

## Expected Results

### Car Detection
- **Types**: Cars, Trucks, Buses
- **Colors**: Red, Orange, Yellow, Green, Blue, Purple, Pink, Black, Gray, White
- **Confidence**: Detection confidence score (0.0 to 1.0)

### License Plate Recognition
- **Text Extraction**: Alphanumeric characters from license plates
- **Confidence**: Text recognition confidence score
- **Note**: Accuracy depends on image quality and plate clarity

## Tips for Best Results

1. **Image Quality**: Use clear, well-lit images
2. **Plate Visibility**: Ensure license plates are not obscured
3. **Angle**: Front or side views work best
4. **Confidence Threshold**: Start with 0.5 and adjust as needed

## Troubleshooting

### Application Won't Start
- Ensure virtual environment is activated
- Check that all dependencies are installed
- Verify Python version (3.8+ required)

### Poor Detection Results
- Try different confidence thresholds
- Use higher quality images
- Ensure good lighting conditions

### License Plate Not Recognized
- Image may be too blurry or distant
- Plate may be partially obscured
- Try a different angle or closer image

## Stopping the Application
Press `Ctrl+C` in the terminal where the application is running.