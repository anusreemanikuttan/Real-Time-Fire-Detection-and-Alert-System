import cv2
import numpy as np
import tensorflow as tf
import winsound
from plyer import notification
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input

model = tf.keras.models.load_model('fire_detection_model.keras')

print("Fire Detection Model Loaded Successfully!")

fire_alert_msg = False

video = cv2.VideoCapture(0)
while True:
    suc, frame = video.read()
    if not suc:
        print("Unable to access webcam")
        break
    img = cv2.resize(frame, (224, 224))
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = np.expand_dims(img, axis=0)
    img = preprocess_input(img)
    prediction = model.predict(img, verbose=0)
    class_index = np.argmax(prediction)
    if class_index == 0 and not fire_alert_msg:
        winsound.Beep(1000, 500)
        notification.notify(
            title="🔥Fire Detection Alert!🔥",
            message="Fire detected! Please check immediately.",
            timeout=10
        )
        fire_alert_msg = True
    elif class_index == 1:
        fire_alert_msg = False
    label = "Fire Detected" if class_index == 0 else "No Fire Detected"
    cv2.putText(frame,label,(20, 40),cv2.FONT_HERSHEY_SIMPLEX,1,(0, 0, 255) if class_index == 0 else (0, 255, 0),2)
    
    cv2.imshow("Fire Detection", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
    if class_index == 0 and not fire_alert_msg:
        winsound.Beep(1000, 500)
        notification.notify(
        title="🔥Fire Detection Alert!🔥",
        message="Fire detected! Please check immediately.",
        timeout=10
        )
        fire_alert_msg = True
    elif class_index == 1:
        fire_alert_msg = False
video.release()
cv2.destroyAllWindows()