import cv2
import numpy

video = cv2.VideoCapture(0)
for i in range(60):
    bval,bg = video.read()
flipped = numpy.flip(bg,axis=1)

while True:
    bvalue,framed=video.read()
    flipped2 = numpy.flip(framed,axis=1)
    cv2.imshow("screen",flipped2)
    cv2.waitKey(0)       
        


