import cv2
import depthai as dai
import numpy as np
evt=-1
font=cv2.FONT_HERSHEY_PLAIN
coord=[]
colorValue=[]
colorCoord=[]
img=np.zeros((250,250,3),np.uint8)
def click(event,x,y,flags,params):
    global pnt
    global evt 
    global colorStr
    global inverseColor
    if event==cv2.EVENT_LBUTTONDOWN:
        print('Mouse Event Was:',event)
        print(x,',',y)
        pnt =(x,y)
        coord.append(pnt)
        print(coord)
        evt=event
    if event==cv2.EVENT_RBUTTONDOWN:
        print('Mouse Event Was:',event)
        blue=int(frame[y,x,0])
        green=int(frame[y,x,1])
        red=int(frame[y,x,2])
        print(blue,green,red)
        color=(blue,green,red)
        colorValue.append(color)
        pos=(x,y)
        colorCoord.append(pos)
        img[:]=(blue,green,red)
        colorStr=str(blue)+','+str(green)+','+str(red)
        inverseColor=(255-blue,255-green,255-red)
        cv2.putText(img,colorStr,(0,50),font,1.5,inverseColor)

cv2.namedWindow('Oak-D_Lite_RgbCam')
cv2.setMouseCallback('Oak-D_Lite_RgbCam',click)

pipeline = dai.Pipeline()

VIDEO_SIZE = (1920, 1080)
cam = pipeline.createColorCamera()

cam.setPreviewSize(400,400)
cam.setVideoSize(VIDEO_SIZE)
cam.setResolution(dai.ColorCameraProperties.SensorResolution.THE_1080_P)
# cam.setInterleaved(False)

cam.setBoardSocket(dai.CameraBoardSocket.CAM_A)

xout = pipeline.createXLinkOut()
xout.setStreamName("RgbCam")
cam.preview.link(xout.input)

with dai.Device(pipeline) as device:
    queue = device.getOutputQueue(name="RgbCam")
    
    while True:
        
        
        imOut=queue.get()
        frame = imOut.getCvFrame()
        # frameSmall=cv2.resize(frame,(300,300))
          
        for pnt in coord:
            cv2.circle(frame,pnt,5,(0,0,255),-1)
            myStr=str(pnt)
            cv2.putText(frame,myStr,pnt,font,1,(0,255,0))
        for color in colorValue:
            a=colorValue.index(color)
            pos=colorCoord[a]
            cv2.circle(frame,pos,5,color,-1)
        
        cv2.imshow("Color_Picked",img)
        cv2.imshow("Oak-D_Lite_RgbCam",frame)
        cv2.moveWindow('Oak-D_Lite_RgbCam',0,0)


        eventKey=cv2.waitKey(1)
        if eventKey==ord('q'):
            break
        if eventKey==ord('c'):
            if coord !=[]:
                coord.pop(-1)
            else:
                print("Nothing to clear")