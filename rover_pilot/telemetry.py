import cv2
import numpy as np
import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.executors import ExternalShutdownException
from nav_msgs.msg import Odometry

class Telemetry(Node):
    def __init__(self):
        super().__init__('telemetry')
        self.create_subscription(Odometry, '/odom', self.on_odom, qos_profile_sensor_data)
    def on_odom(self, msg):
        v = msg.twist.twist.linear.x
        x = msg.pose.pose.position.x
        frame = np.zeros((120, 420, 3), np.uint8)
        cv2.putText(frame, f'Speed: {v:.2f} m/s', (10, 45), 0, 0.8, (255, 255, 255), 2)
        cv2.putText(frame, f'Position X: {x:.2f} m', (10, 95), 0, 0.8, (255, 255, 255), 2)
        cv2.imshow('Telemetry', frame)
        cv2.waitKey(1)

def main():
	rclpy.init()
	try:
		rclpy.spin(Telemetry())
	except (KeyboardInterrupt, ExternalShutdownException):
		pass
