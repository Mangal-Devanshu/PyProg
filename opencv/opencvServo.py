from adafruit_servokit import ServoKit
mykit=ServoKit(channels=16)
import time
mykit.servo[1].angle=90
mykit.servo[0].angle=90

# for i in range(180,0,-1):

#     mykit.servo[1].angle=i
#     mykit.servo[0].angle=i
#     time.sleep(.1)
