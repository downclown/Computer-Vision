import cv2 as cv
import numpy as np

blank = np.zeros((500,500,3) , dtype='uint8')
cv.imshow('blank', blank)


cv.rectangle(blank, (0,0) , (100,100) , (0,255,0) , thickness=cv.FILLED)
cv.imshow('blank', blank)
cv.waitKey(0)