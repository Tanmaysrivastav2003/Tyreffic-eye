import cv2
from ultralytics import YOLO
from notifier import send_alert  # <--- NEW: Import our alert function

# --- Main Program ---
def main():
    # Load the pre-trained YOLOv8 model
    model = YOLO('yolov8n.pt')

    # Open the video file
    video_path = 'test_video.mp4'
    try:
        cap = cv2.VideoCapture(video_path)
    except Exception as e:
        print(f"Error opening video file: {e}")
        return

    if not cap.isOpened():
        print(f"Error: Could not open video stream or file at '{video_path}'")
        return

    # --- NEW: A flag to ensure we only send the alert once ---
    alert_sent = False

    # Loop through the video frames
    while cap.isOpened():
        # Read a frame from the video
        success, frame = cap.read()

        if success:
            # Use the YOLO model to detect and track objects
            results = model.track(frame, persist=True)

            # Get the annotated frame with bounding boxes
            annotated_frame = results[0].plot()

            # --- NEW: Simulated Accident Detection Logic ---
            # This is where you would implement real collision detection.
            # For this demo, we'll trigger an alert if many cars are detected at once.
            car_count = 0
            if results[0].boxes is not None:
                # Iterate through all detected objects
                for cls in results[0].boxes.cls:
                    # Check if the class name is 'car'
                    if model.names[int(cls)] == 'car':
                        car_count += 1

            # --- NEW: Trigger the Alert ---
            # If more than 10 cars are detected AND we haven't sent an alert yet...
            if car_count > 10 and not alert_sent:
                print("ACCIDENT CONDITION MET! SENDING ALERT...")
                # Call the function from notifier.py
                # We can specify the location of the camera in the message
                success = send_alert(location="CCTV-001 on Main Highway")
                if success:
                    print("Alert sent successfully.")
                    alert_sent = True  # Set the flag to true to avoid repeat alerts
                else:
                    print("Failed to send alert.")


            # Display the annotated frame
            cv2.imshow("YOLOv8 Inference", annotated_frame)

            # Break the loop if 'q' is pressed
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
        else:
            # Break the loop if the end of the video is reached
            break

    # Release the video capture object and close the display window
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()