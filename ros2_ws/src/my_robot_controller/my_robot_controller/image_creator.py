#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import numpy as np

class ImageCreator(Node):
    def __init__(self):
        super().__init__('image_creator')
        self.publisher_ = self.create_publisher(Image, 'created_image', 10)
        self.timer = self.create_timer(0.1, self.timer_callback)
        self.bridge = CvBridge()

    def timer_callback(self):
        image = self.create_image()
        msg = self.bridge.cv2_to_imgmsg(image, 'bgr8')
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing created image')

    def create_image(self):
        # Create a blank image with OpenCV
        image = np.zeros((480, 640, 3), dtype=np.uint8)

        # Draw a red circle
        cv2.circle(image, (320, 240), 50, (0, 0, 255), -1)

        # Draw a blue rectangle
        cv2.rectangle(image, (150, 100), (500, 380), (255, 0, 0), 3)

        # Draw a green line
        cv2.line(image, (0, 0), (640, 480), (0, 255, 0), 5)

        return image

def main(args=None):
    rclpy.init(args=args)
    node = ImageCreator()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

