import cv2
import numpy as np
import pytesseract
import easyocr


image_path= "image1.jpg"
img=cv2.imread(image_path)
image=cv2.resize(img,(920,920))
original = image.copy()
points=[]
cropped=None
closed=False

def draw (event,x,y,flag,param):
    if event==1:
        points.append((x,y))

        cv2.circle(image,  (x, y),3,(0, 0, 255),-1)

        if len(points)>1:
            cv2.line(image,points[-2],points[-1],(0, 255, 0),
                1)

cv2.namedWindow(winname="window")
cv2.setMouseCallback("window",draw)
while True:

    cv2.imshow("window",image)
    key=cv2.waitKey(1) & 0xFF

    #complete the selected area
    if key==ord("f") and len(points)>2:
        cv2.line(image, points[-1], points[0], (0, 255, 0),
                 1)
        closed = True

    elif key == ord('s') and closed:
        mask = np.zeros(image.shape[:2],
                        dtype=np.uint8)
        polygon = np.array(points, np.int32)
        cv2.fillPoly(mask, [polygon], 255)

        # Bounding box
        x, y, w, h = cv2.boundingRect(polygon)

        roi = original[y:y + h, x:x + w]
        roi_mask = mask[y:y + h, x:x + w]

        #cropping image through masking
        cropped = cv2.bitwise_and(roi, roi,
                                  mask=roi_mask)

        cv2.imshow("Cropped Polygon", cropped)
        cv2.waitKey(1)

        reader = easyocr.Reader(["en"], gpu=False)
        result = reader.readtext(cropped)

        #text extraction using easyocr
        print("\nEasyOCR Result:")
        for box, text, conf in result:
            print(text)

        #text extraction using pytesseract

        # cv2.destroyAllWindows()
        # text=pytesseract.image_to_string(cropped,lang="eng")
        # print(text)

    #reset all points
    elif key == ord('r'):
        points = []
        image = cv2.resize(img, (920, 920))
        print("Reset points")

    #break from loop
    elif key==ord("x"):
        break




