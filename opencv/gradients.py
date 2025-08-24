import cv2 as cv
import numpy as np
img = cv.imread('silver-tabby-cat-sitting-on-green-background-free-photo.jpg')
cv.imshow('cat', img)

#laplocation
#The Laplacian operator is a second-order derivative used in image processing to detect edges.
#regions of rapid intensity change (edges).


gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('gray', gray)
lap=cv.Laplacian(gray,cv.CV_64F )
lap=np.uint8(np.absolute(lap))
cv.imshow('Laplacian', lap)
sobelx=cv.Sobel(gray,cv.CV_64F,1,0)
sobely=cv.Sobel(gray,cv.CV_64F,0,1)
cv.imshow('sobel x ',sobelx)
cv.imshow('sobely',sobely)
sobel_combined=cv.bitwise_or(sobelx,sobely)
cv.imshow('sobel_combined',sobel_combined)
canny=cv.Canny(gray,150,175)
cv.imshow('canny', canny)


cv.waitKey(0)









cv.waitKey(0)
