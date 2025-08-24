import cv2 as cv

img=  cv.imread('silver-tabby-cat-sitting-on-green-background-free-photo.jpg')

capture = cv.VideoCapture('DOGGY.mp4')
'''while  True:
    isTrue ,frame=capture.read()
    cv.imshow('video',frame)
    if cv.waitKey(20) &0xFF==ord('d'):
        break
capture.release()
cv.destroyAllWindows() '''
def rescale(frame,scale=0.25):
    width=int(frame.shape[1]*scale)
    height=int(frame.shape[0]*scale)
    dimensions=(width,height)
    return cv.resize(frame,dimensions,interpolation=cv.INTER_AREA)
def res(width,height):
     #live video
     capture.set(3,width)
     capture.set(4,height)

resized_image=rescale(img)
    
capture = cv.VideoCapture('DOGGY.mp4')
while  True:
    isTrue ,frame=capture.read()
    if not isTrue:
       break
    frame_resized=rescale(frame)
    cv.imshow('video',frame)
    cv.imshow('video Resized',frame_resized)
    cv.imshow('cat',img)

    cv.imshow('catt',resized_image)
    if cv.waitKey(100) &0xFF==ord('d'):
        break
capture.release()
cv.destroyAllWindows() 
cv.waitKey(0)

