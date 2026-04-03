import cv2
import mediapipe as mp
import pyautogui

hand_detector = mp.solutions.hands


def main():
    cap = cv2.VideoCapture(0)
    try:
        if not cap.isOpened():
            print("Cannot Open camera")
            exit()

        while True:
            ret,frame = cap.read()
            if not ret:
                print("Cant' recieve frame")
                break
            frame = cv2.flip(frame,1)
            cv2.imshow("Live Video",frame)

            if(cv2.waitKey(1)==ord('q')):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()