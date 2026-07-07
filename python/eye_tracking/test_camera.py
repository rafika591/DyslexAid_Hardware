import cv2

print("===================================")
print("DyslexAid Camera Test")
print("===================================")

camera = cv2.VideoCapture(0)

if not camera.isOpened():

    print("Camera Not Found")
    exit()

print("Camera Connected Successfully")

while True:

    success, frame = camera.read()

    if not success:
        break

    cv2.putText(

        frame,

        "DyslexAid Camera Test",

        (20,40),

        cv2.FONT_HERSHEY_SIMPLEX,

        1,

        (0,255,0),

        2

    )

    cv2.imshow(

        "Camera",

        frame

    )

    key = cv2.waitKey(1)

    if key == ord("q"):

        break

camera.release()

cv2.destroyAllWindows()

print("Camera Closed")