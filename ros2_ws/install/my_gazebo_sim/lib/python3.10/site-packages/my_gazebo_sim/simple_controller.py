#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class SimpleController(Node):
    def __init__(self):
        super().__init__('simple_controller')
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)
        self.timer = self.create_timer(0.5, self.timer_callback)
        self.get_logger().info("Simple controller node has been started")

    def timer_callback(self):
        msg = Twist()
        msg.linear.x = 0.5  # Move forward with a speed of 0.5
        msg.angular.z = 0.1  # Rotate with a speed of 0.1
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing cmd_vel')

def main(args=None):
    rclpy.init(args=args)
    node = SimpleController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
