import cv2 as cv
import numpy as np
img = cv.imread('catty.jpg')
cv.imshow('catty',img)
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
#blur=cv.GaussianBlur(img,(5,5),cv.BORDER_DEFAULT)
cv.imshow('gray',gray)
canny=cv.Canny(gray,125,175)
cv.imshow('canny',canny)
#ret,thresh=cv.threshold(gray,125,255,cv.THRESH_BINARY)
contours,hierchies=cv.findContours(canny,cv.RETR_LIST,cv.CHAIN_APPROX_SIMPLE)
#cv.imshow('thresh',thresh)
print(f'{len(contours)}contours found')
blank=np.zeros((1000,1000,3),dtype='uint8')
cv.drawContours(blank,contours,-1,(0,0,255),1)
cv.imshow('contours_drawn',blank)


cv.waitKey (0)