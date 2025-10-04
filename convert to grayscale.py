import cv2
img=cv2.imread('download.jpeg')
#convert to gray scale
if img is None:
    print("Error, Image not found")
else:
     gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
     resized=cv2.resize(img,(400,400))
     cv2.imshow("Grayscale",gray,resized)
     cv2.waitKey(0)
     cv2.destroyAllWindows()
