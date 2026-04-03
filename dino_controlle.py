import cv2
import mediapipe as mp
import pyautogui
import time

# --- Optimization Settings ---
FRAME_WIDTH = 480
FRAME_HEIGHT = 360

# Initialize Camera
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)
cap.set(cv2.CAP_PROP_BUFFERSIZE, 1) # Reduce camera lag

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    model_complexity=0, # Fast inference for CPU
    min_detection_confidence=0.7
)
mp_draw = mp.solutions.drawing_utils

# State tracking
current_action = "none"

print("Starting AI Dino Controller... Press 'q' to exit.")

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    # Process every frame for maximum speed (Real-time)
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    if results.multi_hand_landmarks:
        for hand_lms in results.multi_hand_landmarks:
            # Get Index Finger Tip (Landmark 8)
            index_y = hand_lms.landmark[8].y
            
            # --- JUMP LOGIC (Top 30% of screen) ---
            if index_y < 0.35:
                if current_action != "jumping":
                    pyautogui.press('space')
                    current_action = "jumping"
            
            # --- DUCK LOGIC (Bottom 30% of screen) ---
            elif index_y > 0.65:
                if current_action != "ducking":
                    pyautogui.keyDown('down')
                    current_action = "ducking"
            
            # --- IDLE ZONE (Neutral middle area) ---
            else:
                if current_action == "ducking":
                    pyautogui.keyUp('down')
                current_action = "none"

            # Visual Feedback on Camera
            color = (0, 255, 0) if current_action == "jumping" else (0, 0, 255) if current_action == "ducking" else (255, 255, 0)
            cv2.putText(frame, f"ACTION: {current_action.upper()}", (20, 50), 
                        cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
            mp_draw.draw_landmarks(frame, hand_lms, mp_hands.HAND_CONNECTIONS)

    cv2.imshow("Dino Controller Demo", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
