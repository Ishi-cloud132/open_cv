import cv2 as cv
img= cv.imread('bg.jpg')
img22=cv.imread('group.webp')
scale=0.5
new_width=int(img22.shape[1]*scale)
new_height=int(img22.shape[0]*scale)
img2=cv.resize(img22,(new_width,new_height),interpolation=cv.INTER_AREA)

cv.imshow('person',img)
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
gray2=cv.cvtColor(img2,cv.COLOR_BGR2GRAY)
haar_cascade=cv.CascadeClassifier('haar_face.xml')
faces_react=haar_cascade.detectMultiScale(gray,scaleFactor=1.1,minNeighbors=3)
face_react=haar_cascade.detectMultiScale(gray2,scaleFactor=1.3,minNeighbors=3)

print(f' number of faces found = {len(faces_react)}')
print(f' number of faces found = {len(face_react)}')

for(x,y,w,h)in faces_react:
    cv.rectangle(img,(x,y),(x+w,y+h),(0,255,0),2)
cv.imshow('detected faces',img)
for(x,y,w,h)in face_react:
    cv.rectangle(img2,(x,y),(x+w,y+h),(0,255,0),2)
cv.imshow('detected faces-group',img2)
cv.waitKey(0)