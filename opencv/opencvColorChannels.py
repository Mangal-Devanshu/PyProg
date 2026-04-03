import cv2
import depthai as dai
import numpy as np

def nothing(x):
    pass

# Blue=np.zeros((400,400,3),np.uint8)
# Green=np.zeros((400,400,3),np.uint8)
# Red=np.zeros((400,400,3),np.uint8)
blank=np.zeros((400,400,1),np.uint8)
cv2.namedWindow('comp')
cv2.createTrackbar('blue','comp',10,100,nothing)
cv2.createTrackbar('green','comp',10,100,nothing)
cv2.createTrackbar('red','comp',10,100,nothing)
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

#Setting up queue for oak device from the pipeline
with dai.Device(pipeline) as device:
    queue = device.getOutputQueue(name="RgbCam")
    
    #Setting up loop to show frames
    while True:

        #Setting and converting image from queue to openCv format
        imOut=queue.get()
        frame = imOut.getCvFrame()
        # Blue[:,:,0]=frame[:,:,0]
        # Green[:,:,1]=frame[:,:,1]
        # Red[:,:,2]=frame[:,:,2]
        blue=cv2.getTrackbarPos('blue','comp')//10
        green=cv2.getTrackbarPos('green','comp')//10
        red=cv2.getTrackbarPos('red','comp')//10
        b=cv2.split(frame)[0]*blue
        g=cv2.split(frame)[1]*green
        r=cv2.split(frame)[2]*red
        Blue=cv2.merge((b,blank,blank))
        Green=cv2.merge((blank,g,blank))
        Red=cv2.merge((blank,blank,r)) 
        comp=cv2.merge((b,g,r))        
        #Showing It with openCv
        cv2.imshow("Oak-D_Lite_RgbCam",frame)
        cv2.moveWindow('Oak-D_Lite_RgbCam',0,0)
        cv2.imshow("Blue",Blue)
        cv2.moveWindow('Blue',465,0)
        cv2.imshow("Green",Green)
        cv2.moveWindow('Green',465,450)
        cv2.imshow("Red",Red)
        cv2.moveWindow('Red',0,450)
        cv2.imshow("comp",comp)
        cv2.moveWindow('comp',430*2,0)

        #Creating a break in loop for exit
        eventKey=cv2.waitKey(1)
        if eventKey==ord('q'):
            break