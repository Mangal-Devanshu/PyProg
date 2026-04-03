import cv2
import depthai as dai
import numpy as np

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
cv2.createTrackbar('Hue2Lower','Trackbars',0,179,nothing)
cv2.createTrackbar('Hue2Higher','Trackbars',0,179,nothing)
cv2.createTrackbar('SatLower','Trackbars',37,255,nothing)
cv2.createTrackbar('SatHigher','Trackbars',255,255,nothing)
cv2.createTrackbar('ValLower','Trackbars',48,255,nothing)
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
        Fg=cv2.bitwise_and(frame,frame,mask=FgMaskComp)
        BgMask=cv2.bitwise_not(FgMaskComp)
        Bg=cv2.bitwise_and(frame,frame,mask=BgMask)
        BgMask=cv2.cvtColor(BgMask,cv2.COLOR_GRAY2BGR)
        
        Final=cv2.add(Fg,BgMask)
        #Showing It with openCv
        cv2.imshow("Oak-D_Lite_RgbCam",frame)
        cv2.moveWindow('Oak-D_Lite_RgbCam',0,0)
        
        cv2.imshow("FgMask",FgMask)
        cv2.moveWindow('FgMask',0,450)
        cv2.imshow("Fg",Fg)
        cv2.moveWindow('Fg',470,0)
        cv2.imshow("BgMask",BgMask)
        cv2.moveWindow('BgMask',470,450)
        cv2.imshow("Bg",Bg)
        cv2.moveWindow('Bg',850,0)
        cv2.imshow("Final",Final)
        cv2.moveWindow('Final',850,450)
        #Creating a break in loop for exit
        eventKey=cv2.waitKey(1)
        if eventKey==ord('q'):
            break