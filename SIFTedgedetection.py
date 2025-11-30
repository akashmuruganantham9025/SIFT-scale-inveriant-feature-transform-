import cv2

img = cv2.imread("lotus.jpg")

sift = cv2.SIFT_create()
keypoints, descriptors = sift.detectAndCompute(img, None)

output = cv2.drawKeypoints(img, keypoints, None)

cv2.imshow("SIFT Features", output)
cv2.waitKey(0)
cv2.destroyAllWindows()
