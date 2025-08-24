import cv2 as cv
import numpy as np
blank=np.zeros((500,500,3),dtype='uint8')
cv.imshow('blank',blank)
img=  cv.imread('silver-tabby-cat-sitting-on-green-background-free-photo.jpg')
cv.imshow('cat',img)
#PAINTING
blank[200:300,300:400]=0,0,255
cv.imshow('green',blank)
cv.rectangle(blank,(0,0),(250,500,),(0,0,255),thickness=2)
cv.rectangle(blank,(0,0),(blank.shape[1]//2,blank.shape[0]//2),(0,0,255),thickness=2)
cv.imshow('rectangle',blank)
cv.circle(blank, )
cv.putText(blank,'Hello', (255,255),cv.FONT_HERSHEY_TRIPLEX,1.0,(0,255,0),2)
cv.imshow('text',blank)

cv.waitKey(0)

