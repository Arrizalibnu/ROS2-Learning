#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import Float64
import random

class Node3(Node):
    def __init__(self):
        super().__init__("node3")
        self.number_sub_ = self.create_subscription(Float64, "data_2", self.number_callback, 10)

    def number_callback(self, msg: Float64):
        self.get_logger().info("Receveid: " + str(msg.data))


def main(args=None):
    rclpy.init(args=args)
    node = Node3()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()