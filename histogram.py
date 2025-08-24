import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np


img=cv.imread('1688623.jpg')
blank=np.zeros(img.shape[:2],dtype='uint8')
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
gray_hist=cv.calcHist([gray],[0],None,[256],[0,256])
radius = min(img.shape[0], img.shape[1]) // 3 
mask=cv.circle(blank,(img.shape[1]//2,img.shape[0]//2),radius,255,-1)
masked=cv.bitwise_and(img,img,mask=mask)
cv.imshow('mask', masked)


'''plt.figure()
plt.title('Grayscale Histogram')
plt.xlabel('Bins')
plt.ylabel('# of pixels')
plt.plot(gray_hist)
plt.xlim([0,256])
plt.show()
cv.imshow('gray', gray)
cv.imshow('ele',img)'''
colors=('b','g','r')
for i,col in enumerate(colors):
    hist=cv.calcHist([img],[i],mask,[256],[0,256])
    plt.plot(hist,color=col)
    plt.xlim([0,256])
plt.title('Color Histogram')
plt.xlabel('Bins')
plt.ylabel('# of pixels')
plt.show()
cv.waitKey(0)