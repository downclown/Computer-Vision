import cv2 as cv

# img = cv.imread('photos/cat.jpg')

# cv.imshow('Cat',img)

# cv.waitKey(5000)

capture = cv.VideoCapture('videos/dog.mp4')

while True:
    isTrue, frame = capture.read()
    
    cv.imshow('Dog', frame)
    
    if cv.waitKey(20) & 0xFF==ord('d'):
        break
    
 
capture.release()   
cv.destroyAllWindows()