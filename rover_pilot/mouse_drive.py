import time
import cv2
import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.executors import ExternalShutdownException
from sensor_msgs.msg import Image
from geometry_msgs.msg import Twist
from cv_bridge import CvBridge

class MouseDrive(Node):
    def __init__(self):
        super().__init__('mouse_drive')
        self.drive_speed = self.declare_parameter('drive_speed', 0.2).value
        self.drive_time = self.declare_parameter('drive_time', 2.0).value
        self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.bridge = CvBridge()
        self.vel = self.stop_at = 0.0
        self.create_subscription(Image, '/camera/image_raw', self.on_image, qos_profile_sensor_data)
        cv2.namedWindow('Drive')
        cv2.setMouseCallback('Drive', self.on_click)
        self.create_timer(0.1, self.on_timer)
    def on_image(self, msg):
        frame = cv2.resize(self.bridge.imgmsg_to_cv2(msg, 'bgr8'), (640, 480))
        cv2.line(frame, (0, 240), (640, 240), (0, 255, 255), 2)
        cv2.imshow('Drive', frame)
    def on_click(self, event, x, y, flags, param):
        if event == cv2.EVENT_LBUTTONDOWN:
            self.vel = self.drive_speed if y < 240 else -self.drive_speed
            self.stop_at = time.monotonic() + self.drive_time
        elif event == cv2.EVENT_RBUTTONDOWN:
            self.stop_at = 0.0
    def on_timer(self):
        msg = Twist()
        if time.monotonic() < self.stop_at:
            msg.linear.x = self.vel
        self.cmd_pub.publish(msg)
        cv2.waitKey(1)

def main():
    rclpy.init()
    try:
        rclpy.spin(MouseDrive())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
