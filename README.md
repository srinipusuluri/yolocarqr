# Car Number Plate & Color Recognition System

A Streamlit web application that uses YOLO (You Only Look Once) for object detection and EasyOCR for text recognition to automatically detect car number plates and identify car colors from uploaded images.

## Features

- **Car Detection**: Automatically detects cars, trucks, and buses in images
- **License Plate Recognition**: Extracts text from detected license plates using EasyOCR
- **Color Detection**: Identifies the dominant color of detected vehicles
- **Web Interface**: User-friendly Streamlit interface for uploading and analyzing images
- **Real-time Processing**: Processes images on-demand with adjustable confidence thresholds

## Use Cases

This application is designed for:
- **Parking Management**: Automatic vehicle registration and monitoring
- **Towing Companies**: Quick identification of vehicles for towing operations
- **Traffic Enforcement**: License plate recognition for law enforcement
- **Security Systems**: Vehicle monitoring and access control

## Installation

### Prerequisites

- Python 3.8 or higher
- Virtual environment (recommended)

### Setup

1. **Activate the virtual environment**:
   ```bash
   cd yolocarqr
   source venv/bin/activate
   ```

2. **Install dependencies** (if not already installed):
   ```bash
   pip install -r requirements.txt
   ```

   Note: Most dependencies are already installed in the provided venv.

## Usage

### Running the Application

1. **Activate the virtual environment**:
   ```bash
   cd yolocarqr
   source venv/bin/activate
   ```

2. **Run the Streamlit app**:
   ```bash
   streamlit run app.py
   ```

3. **Open your browser** and navigate to the provided URL (usually http://localhost:8501)

### Using the Application

1. **Upload an image**: Use the file uploader to select an image containing cars
2. **Adjust settings**: Use the sidebar to set the confidence threshold for detection
3. **View results**: The application will display:
   - Original image
   - Processed image with bounding boxes
   - Detection details including car types, colors, and license plate numbers

## Technical Details

### Models Used

- **YOLOv5s**: Pre-trained model for vehicle and license plate detection
- **EasyOCR**: Text recognition model for license plate extraction

### Color Detection Algorithm

The application uses HSV (Hue, Saturation, Value) color space for more accurate color detection:
- Converts detected car regions to HSV
- Defines color ranges for common car colors
- Calculates pixel counts for each color range
- Returns the color with the highest pixel count

### License Plate Recognition

- Extracts the region of interest (license plate) from the detected bounding box
- Converts the image to RGB format for EasyOCR compatibility
- Uses EasyOCR to extract text with confidence scores
- Returns the most confident text recognition result

## Performance Considerations

- **Internet Connection**: Required for the first-time download of YOLO model weights
- **Image Size**: Larger images may take longer to process
- **Confidence Threshold**: Lower thresholds may detect more objects but with lower accuracy
- **Hardware**: GPU acceleration is not utilized in this basic implementation

## Troubleshooting

### Common Issues

1. **Model Loading Errors**:
   - Ensure internet connection is available
   - Check if torch and torchvision are properly installed

2. **OCR Recognition Issues**:
   - License plate text may not be recognized if the image quality is poor
   - Try adjusting the image or using a clearer photo

3. **Color Detection Issues**:
   - Lighting conditions can affect color detection accuracy
   - Very dark or very light cars may be challenging to classify

### Dependencies

All required dependencies are included in the `requirements.txt` file and are pre-installed in the provided virtual environment.

## Development

### Adding Custom Models

To use custom YOLO models for better accuracy:
1. Train a custom YOLO model on your specific dataset
2. Replace the model loading in `load_yolo_model()` function
3. Update the class names if needed

### Improving Accuracy

- Use higher resolution images
- Train custom models on specific license plate formats
- Implement image preprocessing for better OCR results
- Add post-processing for license plate text validation

## License

This project uses libraries with their respective licenses:
- YOLOv5: GPL-3.0 License
- EasyOCR: Apache License 2.0
- Streamlit: Commercial License

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for any improvements or bug fixes.

## Support

For support and questions:
- Check the troubleshooting section above
- Review the code comments for implementation details
- Ensure all dependencies are properly installed