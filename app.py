import streamlit as st
import cv2
import numpy as np
import torch
from PIL import Image
import easyocr
import tempfile
import os

# Set page config
st.set_page_config(
    page_title="Car Plate & Color Recognition",
    page_icon="🚗",
    layout="wide"
)

# Title and description
st.title("🚗 Car Number Plate & Color Recognition System")
st.markdown("""
This application uses YOLO (You Only Look Once) for object detection and EasyOCR for text recognition 
to automatically detect car number plates and identify car colors from uploaded images.
""")

# Initialize EasyOCR reader
@st.cache_resource
def load_ocr_reader():
    return easyocr.Reader(['en'])

# Load YOLO model
@st.cache_resource
def load_yolo_model():
    try:
        # Try to load a pre-trained model for vehicle detection
        model = torch.hub.load('ultralytics/yolov5', 'yolov5s', pretrained=True)
        return model
    except Exception as e:
        st.error(f"Error loading YOLO model: {e}")
        return None

# Color detection function
def detect_car_color(image, bbox):
    """Detect the dominant color of a car given its bounding box"""
    x1, y1, x2, y2 = map(int, bbox)
    
    # Extract the car region
    car_region = image[y1:y2, x1:x2]
    
    # Convert to HSV for better color detection
    hsv = cv2.cvtColor(car_region, cv2.COLOR_BGR2HSV)
    
    # Define color ranges in HSV
    colors = {
        'Red': ([0, 100, 100], [10, 255, 255]),
        'Red': ([170, 100, 100], [180, 255, 255]),  # Red wraps around in HSV
        'Orange': ([10, 100, 100], [25, 255, 255]),
        'Yellow': ([25, 100, 100], [35, 255, 255]),
        'Green': ([35, 100, 100], [85, 255, 255]),
        'Blue': ([85, 100, 100], [130, 255, 255]),
        'Purple': ([130, 100, 100], [160, 255, 255]),
        'Pink': ([160, 100, 100], [170, 255, 255]),
        'Black': ([0, 0, 0], [180, 255, 50]),
        'Gray': ([0, 0, 50], [180, 30, 200]),
        'White': ([0, 0, 200], [180, 30, 255])
    }
    
    # Calculate pixel count for each color
    color_counts = {}
    for color_name, (lower, upper) in colors.items():
        lower = np.array(lower, dtype=np.uint8)
        upper = np.array(upper, dtype=np.uint8)
        
        mask = cv2.inRange(hsv, lower, upper)
        count = cv2.countNonZero(mask)
        color_counts[color_name] = count
    
    # Return the color with maximum pixels
    dominant_color = max(color_counts, key=color_counts.get)
    return dominant_color

# Plate detection function
def detect_plate_text(image, plate_region):
    """Extract text from a detected license plate with enhanced preprocessing"""
    reader = load_ocr_reader()
    
    # Preprocess the plate region for better OCR results
    # Convert BGR to RGB for EasyOCR
    plate_rgb = cv2.cvtColor(plate_region, cv2.COLOR_BGR2RGB)
    
    # Enhance the image for better OCR
    # 1. Convert to grayscale
    gray = cv2.cvtColor(plate_region, cv2.COLOR_BGR2GRAY)
    
    # 2. Apply Gaussian blur to reduce noise
    blurred = cv2.GaussianBlur(gray, (3, 3), 0)
    
    # 3. Apply threshold to get binary image (black text on white background)
    _, binary = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    
    # 4. Apply morphological operations to clean up
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2))
    cleaned = cv2.morphologyEx(binary, cv2.MORPH_CLOSE, kernel)
    
    # 5. Resize for better OCR (if too small)
    height, width = cleaned.shape
    if height < 50:
        scale = 50 / height
        cleaned = cv2.resize(cleaned, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)
    
    # Try OCR on both original and preprocessed images
    results_original = reader.readtext(plate_rgb)
    results_preprocessed = reader.readtext(cleaned)
    
    # Combine results and get the best one
    all_results = results_original + results_preprocessed
    
    if all_results:
        # Sort by confidence and get the best result
        best_result = max(all_results, key=lambda x: x[2])
        text = best_result[1]
        confidence = best_result[2]
        
        # Clean up the text (remove spaces, special characters that aren't alphanumeric)
        import re
        cleaned_text = re.sub(r'[^A-Za-z0-9]', '', text)
        
        return cleaned_text, confidence
    
    return "No text detected", 0

# Main application
def main():
    # Sidebar for settings
    st.sidebar.header("Settings")
    confidence_threshold = st.sidebar.slider(
        "Detection Confidence Threshold", 
        0.0, 1.0, 0.5, 0.1
    )
    
    # Upload image
    uploaded_file = st.file_uploader(
        "Choose an image file", 
        type=["jpg", "jpeg", "png"]
    )
    
    if uploaded_file is not None:
        # Convert uploaded file to OpenCV format
        file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
        image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
        
        # Convert BGR to RGB for display
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        # Create columns for layout
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.subheader("Original Image")
            st.image(image_rgb, use_column_width=True)
        
        with col2:
            st.subheader("Detection Results")
            
            # Load models
            model = load_yolo_model()
            
            if model is not None:
                # Perform detection
                results = model(image_rgb)
                
                # Get predictions
                predictions = results.pred[0]
                
                # Filter by confidence
                high_confidence_preds = predictions[predictions[:, 4] > confidence_threshold]
                
                # Draw bounding boxes
                result_image = image_rgb.copy()
                
                # Track detected cars and plates
                detections = []
                
                for pred in high_confidence_preds:
                    x1, y1, x2, y2, conf, cls = pred
                    class_name = model.names[int(cls)]
                    
                    if class_name in ['car', 'truck', 'bus']:
                        # Draw car bounding box
                        cv2.rectangle(
                            result_image, 
                            (int(x1), int(y1)), 
                            (int(x2), int(y2)), 
                            (0, 255, 0), 2
                        )
                        
                        # Detect car color
                        car_color = detect_car_color(image, (x1, y1, x2, y2))
                        
                        # Add label
                        label = f"{class_name}: {car_color}"
                        cv2.putText(
                            result_image, label, 
                            (int(x1), int(y1)-10), 
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2
                        )
                        
                        detections.append({
                            'type': 'car',
                            'class': class_name,
                            'color': car_color,
                            'bbox': (x1, y1, x2, y2),
                            'confidence': float(conf)
                        })
                    
                    elif class_name == 'license plate':
                        # Draw license plate bounding box
                        cv2.rectangle(
                            result_image, 
                            (int(x1), int(y1)), 
                            (int(x2), int(y2)), 
                            (255, 0, 0), 2
                        )
                        
                        # Extract plate text
                        plate_region = image[int(y1):int(y2), int(x1):int(x2)]
                        plate_text, text_confidence = detect_plate_text(image, plate_region)
                        
                        # Add label
                        label = f"Plate: {plate_text}"
                        cv2.putText(
                            result_image, label, 
                            (int(x1), int(y1)-10), 
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2
                        )
                        
                        detections.append({
                            'type': 'plate',
                            'text': plate_text,
                            'bbox': (x1, y1, x2, y2),
                            'confidence': float(conf),
                            'text_confidence': text_confidence
                        })
                
                # Display results
                st.image(result_image, use_column_width=True)
                
                # Display detection details
                if detections:
                    st.subheader("Detection Details")
                    
                    for i, detection in enumerate(detections):
                        with st.expander(f"Detection {i+1}: {detection['type'].title()}"):
                            if detection['type'] == 'car':
                                st.write(f"**Class:** {detection['class']}")
                                st.write(f"**Color:** {detection['color']}")
                                st.write(f"**Confidence:** {detection['confidence']:.2f}")
                            else:
                                st.write(f"**Type:** License Plate")
                                st.write(f"**Text:** {detection['text']}")
                                st.write(f"**Detection Confidence:** {detection['confidence']:.2f}")
                                st.write(f"**Text Recognition Confidence:** {detection['text_confidence']:.2f}")
                else:
                    st.info("No cars or license plates detected with the current confidence threshold.")
            else:
                st.error("Failed to load YOLO model. Please check your internet connection.")

if __name__ == "__main__":
    main()