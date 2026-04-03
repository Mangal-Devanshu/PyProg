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

img1=np.zeros((400,400,1),np.uint8)
img1[:,0:200]=[255]
img2=np.zeros((400,400,1),np.uint8)
img2[150:250,150:250]=[255]
bitAnd=cv2.bitwise_and(img1,img2)
bitOr=cv2.bitwise_or(img1,img2)
bitXor=cv2.bitwise_xor(img1,img2)
#Setting up queue for oak device from the pipeline
with dai.Device(pipeline) as device:
    queue = device.getOutputQueue(name="RgbCam")
    
    #Setting up loop to show frames
    while True:

        #Setting and converting image from queue to openCv format
        imOut=queue.get()
        frame = imOut.getCvFrame()
        #Showing It with openCv
        frame=cv2.bitwise_and(frame,frame,mask=bitXor)
        cv2.imshow("Oak-D_Lite_RgbCam",frame)
        cv2.moveWindow('Oak-D_Lite_RgbCam',0,0)
        cv2.imshow("img1",img1)
        cv2.moveWindow('img1',465,0)
        cv2.imshow("img2",img2)
        cv2.moveWindow('img2',0,450)
        cv2.imshow("bitAnd",bitAnd)
        cv2.moveWindow('bitAnd',465,450)
        cv2.imshow("bitOr",bitOr)
        cv2.moveWindow('bitOr',430*2,0)
        cv2.imshow("bitXor",bitXor)
        cv2.moveWindow('bitXor',430*2,450)
        #Creating a break in loop for exit
        eventKey=cv2.waitKey(1)
        if eventKey==ord('q'):
            break