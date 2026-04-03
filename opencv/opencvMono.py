import cv2
import depthai as dai
pipeline = dai.Pipeline()


VIDEO_SIZE = (1920, 1080)
monoLeft = pipeline.createMonoCamera()
monoRight = pipeline.createMonoCamera()

# cam.setPreviewSize(300, 300)
# cam.setVideoSize(VIDEO_SIZE)
# cam.setResolution(dai.ColorCameraProperties.SensorResolution.THE_1080_P)
# cam.setInterleaved(False)

monoLeft.setBoardSocket(dai.CameraBoardSocket.LEFT)
monoRight.setBoardSocket(dai.CameraBoardSocket.RIGHT)

monoLeft.setResolution(dai.MonoCameraProperties.SensorResolution.THE_480_P)
monoRight.setResolution(dai.MonoCameraProperties.SensorResolution.THE_480_P)
xoutLeft = pipeline.createXLinkOut()
xoutLeft.setStreamName("MonoLeft")

xoutRight = pipeline.createXLinkOut()
xoutRight.setStreamName("MonoRight")
monoLeft.out.link(xoutLeft.input)
monoRight.out.link(xoutRight.input)

with dai.Device(pipeline) as device:
    queue = device.getOutputQueue(name="MonoLeft")
    queue2 = device.getOutputQueue(name="MonoRight")
    while True:
       
        frame=queue.get()
        frame2=queue2.get()
        imOut = frame.getCvFrame()
        imOut2= frame2.getCvFrame()
        cv2.imshow("MonoLeft",imOut)
        cv2.imshow("MonoRight",imOut2)
        cv2.moveWindow("MonoLeft",0,0)
        cv2.moveWindow("MonoRight",700,0)
        if cv2.waitKey(1)==ord('q'):
            break

