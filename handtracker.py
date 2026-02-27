import cv2
import mediapipe as mp

mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = hands.process(img_rgb)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(
                img,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

    cv2.imshow("Hand Tracking", img)

    if cv2.waitKey(1) & 0xFF == 27:  # ESC key
        break

cap.release()
cv2.destroyAllWindows()






# import cv2
# import mediapipe as mp
# mp_drawing=mp.solutions.drawing_utils
# mp_drawing_styles=mp.solutions.drawing_styles
# mphands=mp.solutions.hands

# cap=cv2.VideoCapture(0)
# hands=mphands.Hands()
# while True:
#     data,image=cap.read()
#     #flip the image
#     image=cv2.cvtColor(cv2.flip(image,1),cv2.COLOR_BGR2RGB)
#     #storing the results
#     results=hands.process(image)
#     image=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
#     if results.multi_hand_landmarks:
#         mp_drawing.draw_landmarks(
#             image,
#             hand_landmarks,mphands.HAND_CONNECTIONS)
#         cv2.imshow('Handtracker',image)
#         cv2.waitkey(1)