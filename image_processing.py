import cv2
import numpy as np

def grayscale(img):
    return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

def binary(gray):
    _,b=cv2.threshold(gray,127,255,cv2.THRESH_BINARY)
    return b

def histogram_equalization(gray):
    return cv2.equalizeHist(gray)

def brightness(img,value=40):
    return cv2.convertScaleAbs(img,alpha=1,beta=value)

def mean_filter(img):
    return cv2.blur(img,(5,5))

def median_filter(img):
    return cv2.medianBlur(img,5)

def gaussian_filter(img):
    return cv2.GaussianBlur(img,(5,5),0)

def sobel(gray):
    sx=cv2.Sobel(gray,cv2.CV_64F,1,0,ksize=3)
    sy=cv2.Sobel(gray,cv2.CV_64F,0,1,ksize=3)
    mag=np.sqrt(sx**2+sy**2)
    return np.uint8(np.clip(mag,0,255))

def canny(gray):
    return cv2.Canny(gray,50,150)

def threshold(gray):
    _,t=cv2.threshold(gray,127,255,cv2.THRESH_BINARY)
    return t
