import cv2
import mediapipe as mp
import numpy as np
import threading
import pyttsx3

engine = pyttsx3.init()
alert_lock = threading.Lock()

def speak_alert():
    """Speak alert in a thread safely"""
    if alert_lock.locked():
        return
    with alert_lock:
        engine.say("Wake up!")
        engine.runAndWait()


mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(refine_landmarks=True, max_num_faces=1)

mp_drawing = mp.solutions.drawing_utils
drawing_spec = mp_drawing.DrawingSpec(thickness=1, circle_radius=1)

def eye_aspect_ratio(eye_landmarks):
    A = np.linalg.norm(eye_landmarks[1] - eye_landmarks[5])
    B = np.linalg.norm(eye_landmarks[2] - eye_landmarks[4])
    C = np.linalg.norm(eye_landmarks[0] - eye_landmarks[3])
    return (A + B) / (2.0 * C)

EAR_THRESH = 0.25      
EAR_CONSEC_FRAMES = 15  
ALARM_INTERVAL_FRAMES = 50  

state = {
    "COUNTER": 0,
    "ALARM_COUNTER": 0
}

cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    h, w = frame.shape[:2]
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb)

    status = "Attentive"
    color = (0, 255, 0)

    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:
            mesh_points = np.array([(int(p.x * w), int(p.y * h)) 
                                    for p in face_landmarks.landmark])

            mp_drawing.draw_landmarks(
                image=frame,
                landmark_list=face_landmarks,
                connections=mp_face_mesh.FACEMESH_CONTOURS,
                landmark_drawing_spec=drawing_spec,
                connection_drawing_spec=mp_drawing.DrawingSpec(color=(0,255,0), thickness=1)
            )

            LEFT_EYE_IDX = [33, 160, 158, 133, 153, 144]
            RIGHT_EYE_IDX = [362, 385, 387, 263, 373, 380]

            left_eye = mesh_points[LEFT_EYE_IDX]
            right_eye = mesh_points[RIGHT_EYE_IDX]

            leftEAR = eye_aspect_ratio(left_eye)
            rightEAR = eye_aspect_ratio(right_eye)
            ear = (leftEAR + rightEAR) / 2.0

            cv2.polylines(frame, [left_eye], True, (255, 0, 0), 1)
            cv2.polylines(frame, [right_eye], True, (255, 0, 0), 1)

            iris_left = mesh_points[468]
            iris_right = mesh_points[473]
            iris_avg = ((iris_left[0] + iris_right[0]) // 2,
                        (iris_left[1] + iris_right[1]) // 2)

            cv2.circle(frame, tuple(iris_left), 3, (0, 0, 255), -1)
            cv2.circle(frame, tuple(iris_right), 3, (0, 0, 255), -1)
            cv2.circle(frame, iris_avg, 4, (0, 255, 255), -1)

            gaze = "Center"
            if iris_avg[0] < w // 3:
                gaze = "Left"
            elif iris_avg[0] > 2 * w // 3:
                gaze = "Right"
            elif iris_avg[1] < h // 3:
                gaze = "Up"
            elif iris_avg[1] > 2 * h // 3:
                gaze = "Down"

            if iris_avg[0] < w // 3 and iris_avg[1] < h // 3:
                gaze = "Up-Left"
            elif iris_avg[0] > 2 * w // 3 and iris_avg[1] < h // 3:
                gaze = "Up-Right"
            elif iris_avg[0] < w // 3 and iris_avg[1] > 2 * h // 3:
                gaze = "Down-Left"
            elif iris_avg[0] > 2 * w // 3 and iris_avg[1] > 2 * h // 3:
                gaze = "Down-Right"

            cv2.putText(frame, f"Gaze: {gaze}", (30, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)

            if ear < EAR_THRESH:
                state["COUNTER"] += 1
                if state["COUNTER"] >= EAR_CONSEC_FRAMES:
                    state["ALARM_COUNTER"] += 1
                    status = "Drowsy"
                    color = (0, 0, 255)
                    if state["ALARM_COUNTER"] >= ALARM_INTERVAL_FRAMES:
                        threading.Thread(target=speak_alert, daemon=True).start()
                        state["ALARM_COUNTER"] = 0
            else:
                state["COUNTER"] = 0
                state["ALARM_COUNTER"] = 0
                status = "Attentive" if gaze == "Center" else "Distracted"
                color = (0, 255, 0) if status == "Attentive" else (0, 255, 255)

    cv2.putText(frame, f"Status: {status}", (30, 110),
                cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)
    cv2.rectangle(frame, (0, 0), (w, h), color, 3)

    cv2.imshow("Attention & Drowsiness Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()