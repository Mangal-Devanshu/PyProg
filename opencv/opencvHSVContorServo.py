import cv2
import depthai as dai
import numpy as np
from adafruit_servokit import ServoKit
mykit=ServoKit(channels=16)
import time

xAngle=50
yAngle=1

#Creating a pipeline for oak device
def setAndLinkCameraObject():
    global pipeline
    #Creating pipeline for oak device
    pipeline = dai.Pipeline()

    #Creating Camera Object(An Internal Link from host to Oak)
    cam = pipeline.createColorCamera()
    cam.setBoardSocket(dai.CameraBoardSocket.CAM_A)

    #Setting Params For Camera Object
    VIDEO_SIZE = (1920, 1080)
    cam.setPreviewSize(400,400)
    cam.setVideoSize(VIDEO_SIZE)
    cam.setResolution(dai.ColorCameraProperties.SensorResolution.THE_1080_P)

    #Creating a Xlink out from oak device
    xout = pipeline.createXLinkOut()
    xout.setStreamName("RgbCam")

    #Connecting that link with Camera object
    cam.preview.link(xout.input)
    pass
setAndLinkCameraObject()

def nothing(x):
    pass
smartiesImg=cv2.imread('smarties.png')
cv2.namedWindow('Trackbars')
cv2.createTrackbar('HueLower','Trackbars',40,179,nothing)
cv2.createTrackbar('HueHigher','Trackbars',81,179,nothing)
cv2.createTrackbar('Hue2Lower','Trackbars',31,179,nothing)
cv2.createTrackbar('Hue2Higher','Trackbars',42,179,nothing)
cv2.createTrackbar('SatLower','Trackbars',56,255,nothing)
cv2.createTrackbar('SatHigher','Trackbars',255,255,nothing)
cv2.createTrackbar('ValLower','Trackbars',35,255,nothing)
cv2.createTrackbar('ValHigher','Trackbars',255,255,nothing)
cv2.moveWindow('Trackbars',1180,0)
#Setting up queue for oak device from the pipeline
with dai.Device(pipeline) as device:
    queue = device.getOutputQueue(name="RgbCam")
    
    #Setting up loop to show frames
    while True:

        #Setting and converting image from queue to openCv format
        imOut=queue.get()
        frame = imOut.getCvFrame()
        # frame=smartiesImg
        hsv=cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
        hueLow=cv2.getTrackbarPos('HueLower','Trackbars')
        hue2Up=cv2.getTrackbarPos('Hue2Higher','Trackbars')
        hue2Low=cv2.getTrackbarPos('Hue2Lower','Trackbars')
        hueUp=cv2.getTrackbarPos('HueHigher','Trackbars')
        satLow=cv2.getTrackbarPos('SatLower','Trackbars')
        satUp=cv2.getTrackbarPos('SatHigher','Trackbars')
        valLow=cv2.getTrackbarPos('ValLower','Trackbars')
        valUp=cv2.getTrackbarPos('ValHigher','Trackbars')

        L_b=np.array([hueLow,satLow,valLow])
        U_b=np.array([hueUp,satUp,valUp])

        L_b2=np.array([hue2Low,satLow,valLow])
        U_b2=np.array([hue2Up,satUp,valUp])

        FgMask=cv2.inRange(hsv,L_b,U_b)
        FgMask2=cv2.inRange(hsv,L_b2,U_b2)
        FgMaskComp=cv2.add(FgMask,FgMask2)
        
        _,contours,_ = cv2.findContours(FgMaskComp, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        contours=sorted(contours,key=lambda x:cv2.contourArea(x),reverse=True)
        for cnt in contours:
            area=cv2.contourArea(cnt)
            (x,y,w,h)=cv2.boundingRect(cnt)
            if area>=250:
                cv2.line(frame,(0,y+h//2),(400,y+h//2),(255,0,0),2)
                cv2.line(frame,(x+w//2,0),(x+w//2,400),(255,0,0),2)
                MoveinX=(x+w/2)-200
                MoveinY=200-(y+h/2)
                
                if abs(MoveinX)>20 :
                    xAngle=xAngle-MoveinX/33
     
                if abs(MoveinY)>20  :
                    yAngle=yAngle-MoveinY/33
                if xAngle>180:
                    xAngle=180
                if yAngle>180:
                    yAngle=180
                if xAngle<0:
                    xAngle=0
                if yAngle<0:
                    yAngle=0   
                print(MoveinX,MoveinY)
                print(xAngle,yAngle)
                mykit.servo[0].angle=xAngle
                mykit.servo[1].angle=yAngle
                break
      
        # cv2.drawContours(frame,contours,0,(255,0,0),3)
        #Showing It with openCv
        cv2.imshow("Oak-D_Lite_RgbCam",frame)
        cv2.moveWindow('Oak-D_Lite_RgbCam',0,0)
        
        cv2.imshow("FgMaskComp",FgMaskComp)
        cv2.moveWindow('FgMaskComp',0,450)

        #Creating a break in loop for exit
        eventKey=cv2.waitKey(1)
        if eventKey==ord('q'):
            break