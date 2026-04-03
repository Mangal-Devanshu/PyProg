import cv2
import depthai as dai
pipeline = dai.Pipeline()


VIDEO_SIZE = (1920, 1080)
cam = pipeline.createColorCamera()

cam.setPreviewSize(300, 300)
cam.setVideoSize(VIDEO_SIZE)
cam.setResolution(dai.ColorCameraProperties.SensorResolution.THE_1080_P)
# cam.setInterleaved(False)

cam.setBoardSocket(dai.CameraBoardSocket.CAM_A)

xout = pipeline.createXLinkOut()
xout.setStreamName("RgbCam")
cam.preview.link(xout.input)

x=50 
y=100
increaseX =True
increaseY =False


with dai.Device(pipeline) as device:
    queue = device.getOutputQueue(name="RgbCam")
    
    while True:
        
        
        imOut=queue.get()
        frame = imOut.getCvFrame()
        if x==0:
            increaseX=True
        if x==250:
            increaseX=False
        if y==0:
            increaseY=True
        if y==250:
            increaseY=False
        if increaseX:
            x+=2
        else:
            x-=2
        if increaseY:
            y+=2
        else:
            y-=2
                 
        
        frame = cv2.rectangle(frame,(x,y),(x+50,y+50),(0,0,255),-1)   
        cv2.imshow("Oak-D_Lite_RgbCam",frame)
        cv2.moveWindow('Oak-D_Lite_RgbCam',0,0)

        gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        cv2.imshow("Oak-D_Lite_GrayCam",gray)
        cv2.moveWindow('Oak-D_Lite_GrayCam',360,0)
        if cv2.waitKey(1)==ord('q'):
            break

