import cv2 #Library for computer vision

img = cv2.imread("pandya.jpg")  #read the image
grayimg = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)  #convert to gray scale
cv2.imwrite("graypandya.jpg", grayimg)  #save the gray scale image

cv2.imshow("orig",img)  #display original image
                 #(you can use any one of the code for our wish we need the gray scale image or original image)
cv2.imshow("gray", grayimg) #display gray scale image

cv2.waitKey(0)
cv2.destroyAllwindows()          #want to stop this infinite process press x to stop