import cv2
import depthai as dai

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

cvLogo=cv2.imread('pl.jpg')
cvLogo=cv2.resize(cvLogo,(100,100))
cvGrayLogo=cv2.cvtColor(cvLogo,cv2.COLOR_BGR2GRAY)
_,BgMask=cv2.threshold(cvGrayLogo,225,255,cv2.THRESH_BINARY)
FgMask=cv2.bitwise_not(BgMask)
Fg=cv2.bitwise_and(cvLogo,cvLogo,mask=FgMask)
cv2.namedWindow('Oak-D_Lite_RgbCam')
cv2.createTrackbar('Opacity','Oak-D_Lite_RgbCam',0,100,nothing)
x=20
y=10
increaseX=True
increaseY=True

#Setting up queue for oak device from the pipeline
with dai.Device(pipeline) as device:
    queue = device.getOutputQueue(name="RgbCam")
    
    #Setting up loop to show frames
    while True:
        

        if x==-10:
            increaseX=True
        if x==310:
            increaseX=False
        if y==-10:
            increaseY=True
        if y==310:
            increaseY=False
        if increaseX:
            x+=2
        else:
            x-=2
        if increaseY:
            y+=2
        else:
            y-=2

        #Setting and converting image from queue to openCv format
        imOut=queue.get()
        frame = imOut.getCvFrame()
        
        ROI=frame[y+10:y+90,x+10:x+90].copy()
        Bg=cv2.bitwise_and(ROI,ROI,mask=BgMask[10:90,10:90])
        
        frame[y+10:y+90,x+10:x+90]=Bg
        
        compImg=cv2.add(frame[y+10:y+90,x+10:x+90],Fg[10:90,10:90])
        frame[y+10:y+90,x+10:x+90]=compImg
        
        Opacity=cv2.getTrackbarPos('Opacity','Oak-D_Lite_RgbCam')

        Blended=cv2.addWeighted(ROI,Opacity/100,compImg,1-Opacity/100,0)
        frame[y+10:y+90,x+10:x+90]=Blended
        #Showing It with openCv
        cv2.imshow("Oak-D_Lite_RgbCam",frame)
        cv2.moveWindow('Oak-D_Lite_RgbCam',0,0)
        cv2.imshow("cvLogo",cvLogo)
        cv2.moveWindow('cvLogo',465,0)
        cv2.imshow("cvGrayLogo",cvGrayLogo)
        cv2.moveWindow('cvGrayLogo',565,0)
        cv2.imshow("BgMask",BgMask)
        cv2.moveWindow('BgMask',665,0)
        cv2.imshow("Bg",Bg)
        cv2.moveWindow('Bg',765,0)
        cv2.imshow("FgMask",FgMask)
        cv2.moveWindow('FgMask',865,0)
        cv2.imshow("Fg",Fg)
        cv2.moveWindow('Fg',965,0)
        cv2.imshow("compImg",compImg)
        cv2.moveWindow('compImg',1065,0)
        cv2.imshow("Blended",Blended)
        cv2.moveWindow('Blended',1165,0)

        #Creating a break in loop for exit
        eventKey=cv2.waitKey(1)
        if eventKey==ord('q'):
            break