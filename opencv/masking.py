import cv2 as cv
import numpy as np
img=cv.imread('catty.jpg')
cv.imshow('catty',img)
print(img.shape)

blank=np.zeros((img.shape[0],img.shape[1]),dtype='uint8')
cv.imshow('blank', blank)
radius = min(img.shape[0], img.shape[1]) // 4 
mask=cv.circle(blank,(img.shape[1]//2,img.shape[0]//2),radius,255,-1)
cv.imshow('mask',mask)
cv.imwrite("mask.jpg", mask)
masked=cv.bitwise_and(img,img,mask=mask)
cv.imshow('masked', masked)
cv.imwrite("masked.jpg", masked)
blank2=np.zeros((img.shape[0],img.shape[1]),dtype='uint8')
mask2=cv.rectangle(blank2,(img.shape[1]//2,img.shape[0]//2),(img.shape[1]//2+400,img.shape[0]//2+400),255,-1)
masked2=cv.bitwise_and(img,img,mask=mask2)
cv.imwrite("masked2.jpg", masked2)
cv.waitKey(0)
cv.destroyAllWindows()