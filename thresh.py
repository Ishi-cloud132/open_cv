import cv2 as cv
img = cv.imread('silver-tabby-cat-sitting-on-green-background-free-photo.jpg')
cv.imshow('cat', img)
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow('gray', gray)
threshold,thresh=cv.threshold(gray,150,255,cv.THRESH_BINARY)
threshold,thresh_inv=cv.threshold(gray,150,255,cv.THRESH_BINARY_INV)
cv.imshow('simple thresh', thresh)
cv.imshow('simple thresh inv', thresh_inv)
adaptive_thresh=cv.adaptiveThreshold(gray,255,cv.ADAPTIVE_THRESH_MEAN_C,cv.THRESH_BINARY,20,0)
cv.imshow('adaptive thresh', adaptive_thresh)
 
cv.waitKey(0)