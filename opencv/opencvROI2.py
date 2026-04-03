import cv2
import depthai as dai

pntDownX=0
pntDownY=0
pntUpX=0
pntUpY=0
evt=-1
def click(event,x,y,flags,param):
    global pntDownX,pntDownY,pntUpX,pntUpY,evt
   
    if event == cv2.EVENT_LBUTTONDOWN:
        pntDownX=x
        pntDownY=y
        evt=event
    if event == cv2.EVENT_LBUTTONUP:
        pntUpX=x
        pntUpY=y
        evt=event
cv2.namedWindow("Oak-D_Lite_RgbCam")
cv2.setMouseCallback('Oak-D_Lite_RgbCam',click)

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
        if evt!=1:
            cv2.rectangle(frame,(pntDownX,pntDownY),(pntUpX,pntUpY),(0,255,0),1)
            if pntUpX!=0 and pntUpY !=0 and pntUpY>pntDownY and pntUpX>pntDownX: 
                ROI=frame[pntDownY:pntUpY,pntDownX:pntUpX]
                cv2.imshow("ROI",ROI)
                cv2.moveWindow("ROI",500,0)
        #Showing It with openCv
        cv2.imshow("Oak-D_Lite_RgbCam",frame)
        cv2.moveWindow('Oak-D_Lite_RgbCam',0,0)

        #Creating a break in loop for exit
        eventKey=cv2.waitKey(1)
        if eventKey==ord('q'):
            break