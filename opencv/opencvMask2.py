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
    cam.setPreviewSize(200,200)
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
cv2.namedWindow('compFinal')
cvImg=cv2.imread('cv.jpg')
cvImg=cv2.resize(cvImg,(200,200))
cvLogoGray=cv2.cvtColor(cvImg,cv2.COLOR_BGR2GRAY)
cv2.createTrackbar('Opacity','compFinal',50,100,nothing)
_,BgMask=cv2.threshold(cvLogoGray,225,255,cv2.THRESH_BINARY)
FgMask=cv2.bitwise_not(BgMask)

#Setting up queue for oak device from the pipeline
with dai.Device(pipeline) as device:
    queue = device.getOutputQueue(name="RgbCam")
    
    #Setting up loop to show frames
    while True:

        #Setting and converting image from queue to openCv format
        imOut=queue.get()
        frame = imOut.getCvFrame()
        #Showing It with openCv
        Opacity=cv2.getTrackbarPos('Opacity','compFinal')
        Bg=cv2.bitwise_and(frame,frame,mask=BgMask)
        Fg=cv2.bitwise_and(cvImg,cvImg,mask=FgMask)
        compImg=cv2.add(Bg,Fg)
        Blended=cv2.addWeighted(frame,Opacity/100,cvImg,1-Opacity/100,0)
        Fg2=cv2.bitwise_and(Blended,Blended,mask=FgMask)
        compFinal=cv2.add(Bg,Fg2)

        

        cv2.imshow("Oak-D_Lite_RgbCam",frame)
        cv2.moveWindow('Oak-D_Lite_RgbCam',0,0)
        cv2.imshow("cvImg",cvLogoGray)
        cv2.moveWindow('cvImg',0,220)
        cv2.imshow("BgMask",BgMask)
        cv2.moveWindow('BgMask',465//2,450//2)
        cv2.imshow("Bg",Bg)
        cv2.moveWindow('Bg',465//2,0)
        cv2.imshow("FgMask",FgMask)
        cv2.moveWindow('FgMask',430*2//2,450//2)
        cv2.imshow("Fg",Fg)
        cv2.moveWindow('Fg',430*2//2,0)
        cv2.imshow("compImg",compImg) 
        cv2.moveWindow('compImg',410*3//2,0)
        cv2.imshow("Blended",Blended) 
        cv2.moveWindow('Blended',410*3//2,450//2)
        cv2.imshow("Fg2",Fg2)
        cv2.moveWindow('Fg2',410*4//2,0)
        cv2.imshow("compFinal",compFinal)
        cv2.moveWindow('compFinal',410*4//2,450//2)
        
        #Creating a break in loop for exit
        eventKey=cv2.waitKey(1)
        if eventKey==ord('q'):
            break 