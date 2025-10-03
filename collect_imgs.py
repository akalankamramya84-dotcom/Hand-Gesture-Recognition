import os
import cv2

# Set up data directory
DATA_DIR = './data'
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

# Parameters
number_of_classes = 10
dataset_size = 50

# Try different camera indices if the camera index 2 is unavailable
cap = None
for i in range(10):  # Try indices 0, 1, 2
    cap = cv2.VideoCapture(i)
    if cap.isOpened():
        print(f"Camera initialized with index {i}")
        break
    cap.release()  # Release if this index doesn't work

# Check if camera opened successfully
if not cap or not cap.isOpened():
    print("Error: Could not open camera.")
else:
    for j in range(number_of_classes):
        # Create directory for each class
        class_dir = os.path.join(DATA_DIR, str(j))
        if not os.path.exists(class_dir):
            os.makedirs(class_dir)

        print('Collecting data for class {}'.format(j))

        # Initial instruction display loop
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Failed to capture image.")
                break
            cv2.putText(frame, 'Ready? Press "Q" to start!', (100, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.3, (0, 255, 0), 3,
                        cv2.LINE_AA)
            cv2.imshow('frame', frame)
            if cv2.waitKey(25) == ord('q'):
                break

        # Data collection loop
        counter = 0
        while counter < dataset_size:
            ret, frame = cap.read()
            if not ret:
                print("Failed to capture image.")
                break
            cv2.imshow('frame', frame)
            cv2.waitKey(25)
            # Save image to class directory
            cv2.imwrite(os.path.join(class_dir, '{}.jpg'.format(counter)), frame)
            counter += 1

    # Release resources
    cap.release()
    cv2.destroyAllWindows()
