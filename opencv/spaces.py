import cv2 as cv

img = cv.imread('ele.webp')
if img is None:
    
    print("Error: Image not found.")
cv.imshow('el',img)


gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow('gray', gray)

hsv= cv.cvtColor(img,cv.COLOR_BGR2HSV)
cv.imshow('HSV',hsv)
lab=cv.cvtColor(img,cv.COLOR_BGR2LAB)
cv.imshow('LAB',lab)
cv.waitKey(0)
