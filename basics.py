import cv2 as cv
img = cv.imread('R.jpeg')
def rescale(frame,scale=0.25):
    width=int(frame.shape[1]*scale)
    height=int(frame.shape[0]*scale)
    dimensions=(width,height)
    return cv.resize(frame,dimensions,interpolation=cv.INTER_AREA)
img_resized=rescale(img)
cv.imshow('rabbit',img_resized)
#conversion to grayscale
gray=cv.cvtColor(img_resized,cv.COLOR_BGR2GRAY)
cv.imshow('gray',gray)
#blur
blur=cv.GaussianBlur(img_resized,(7,7),cv.BORDER_DEFAULT)
cv.imshow('blur',blur)
canny=cv.Canny(img_resized,125,175)
cv.imshow('canny',canny)
cv.waitKey(0)