import cv2
import depthai as dai

x=50 
y=100
increaseX =True
increaseY =False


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
        
        if x==0:
            increaseX=True
        if x==300:
            increaseX=False
        if y==0:
            increaseY=True
        if y==300:
            increaseY=False
        if increaseX:
            x+=2
        else:
            x-=2
        if increaseY:
            y+=2
        else:
            y-=2
        
        ROI= frame.copy()
        frame=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        frame=cv2.cvtColor(frame,cv2.COLOR_GRAY2BGR)
        frame[y:y+100,x:x+100]=ROI[y:y+100,x:x+100]
        frame = cv2.rectangle(frame,(x,y),(x+100,y+100),(0,0,255),1)
        #Showing It with openCv
        
            
        

        cv2.imshow("Oak-D_Lite_RgbCam",frame)
        cv2.moveWindow('Oak-D_Lite_RgbCam',0,0)

        #Creating a break in loop for exit
        eventKey=cv2.waitKey(1)
        if eventKey==ord('q'):
            break