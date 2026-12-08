import numpy as np
import cv2



canvas = np.zeros((300, 300, 3), dtype=np.uint8)

green = (0, 255, 0)
cv2.line(canvas, (0, 0), (300, 300), green)
cv2.imshow("Canvas", canvas)
cv2.waitKey(0)


red = (0, 0, 255)
cv2.line(canvas, (300, 0), (0, 300), red, 3)
cv2.imshow("Canvas", canvas)
cv2.waitKey(0)

cv2.rectangle(canvas, (10, 10), (60, 60), green)
cv2.imshow("Canvas", canvas)
cv2.waitKey(0)


blue = (255, 0, 0)
cv2.line(canvas, (150, 150), (300, 300), blue, 3)
cv2.imshow("Canvas", canvas)
cv2.waitKey(0)



canvas2 = np.zeros((400, 400, 3), dtype=np.uint8)

cv2.rectangle(canvas2, (0, 0), (100, 50), green)
cv2.imshow("Canvas2", canvas2)
cv2.waitKey(0)

