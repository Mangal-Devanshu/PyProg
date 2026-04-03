import cv2
import depthai as dai

def nothing(x):
    pass

cv2.namedWindow('Oak-D_Lite_RgbCam')
cv2.createTrackbar('xVal','Oak-D_Lite_RgbCam',0,400,nothing)
cv2.createTrackbar('yVal','Oak-D_Lite_RgbCam',0,400,nothing)
cv2.createTrackbar('height','Oak-D_Lite_RgbCam',0,400,nothing)
cv2.createTrackbar('width','Oak-D_Lite_RgbCam',0,400,nothing)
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

        xVal=cv2.getTrackbarPos('xVal','Oak-D_Lite_RgbCam')
        yVal=cv2.getTrackbarPos('yVal','Oak-D_Lite_RgbCam')
        height=cv2.getTrackbarPos('height','Oak-D_Lite_RgbCam')
        width=cv2.getTrackbarPos('width','Oak-D_Lite_RgbCam')

        cv2.rectangle(frame,(xVal,yVal),(xVal+width,yVal+height),(0,255,0),3)
        
        #Showing It with openCv
        cv2.imshow("Oak-D_Lite_RgbCam",frame)
        cv2.moveWindow('Oak-D_Lite_RgbCam',0,0)

        #Creating a break in loop for exit
        eventKey=cv2.waitKey(1)
        if eventKey==ord('q'):
            break