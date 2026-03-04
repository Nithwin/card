import cv2
from ultralytics import YOLO
import os

def main():
    # Load the YOLO model
    model_path = "idcard.pt"
    print(f"Loading YOLO model from {model_path}...")
    model = YOLO(model_path)
    print("Model loaded successfully!")
    
    # Create output directory if it doesn't exist
    output_dir = "output"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"Created output directory: {output_dir}")
    
    # List of images to process
    image_files = ["person.jpg", "card.jpg", "zoomed_person.jpg"]
    
    print("\nStarting image detection...")
    print("-" * 50)
    
    for image_file in image_files:
        # Check if image exists
        if not os.path.exists(image_file):
            print(f"Warning: {image_file} not found. Skipping...")
            continue
        
        print(f"\nProcessing: {image_file}")
        
        # Read the image
        image = cv2.imread(image_file)
        
        if image is None:
            print(f"Error: Could not read {image_file}")
            continue
        
        # Run YOLO detection on the image
        results = model(image)
        
        # Draw results on the image
        annotated_image = results[0].plot()
        
        # Generate output filename
        base_name = os.path.splitext(image_file)[0]
        output_path = os.path.join(output_dir, f"{base_name}_detected.jpg")
        
        # Save the annotated image
        cv2.imwrite(output_path, annotated_image)
        print(f"Saved detected image to: {output_path}")
        
        # Print detection summary
        if len(results[0].boxes) > 0:
            print(f"  Detections found: {len(results[0].boxes)}")
            for i, box in enumerate(results[0].boxes):
                cls = int(box.cls[0])
                conf = float(box.conf[0])
                class_name = results[0].names[cls]
                print(f"    {i+1}. {class_name}: {conf:.2f}")
        else:
            print("  No detections found")
    
    print("\n" + "-" * 50)
    print("Detection complete! Check the 'output' folder for results.")

if __name__ == "__main__":
    main()

