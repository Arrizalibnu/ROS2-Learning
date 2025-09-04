#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import String
from example_interfaces.msg import Float64
from example_interfaces.srv import SetBool

class MyNode(Node):
    def __init__(self):
        super().__init__("my_node")
        self.temperature_ = 0.0
        self.pub_ = self.create_publisher(String, "some_text", 10)
        self.timer_ = self.create_timer(0.1, callback=self.publish_text)
        self.create_service(SetBool, "start_robot", callback=self.temperature_callback)
    
    def publish_text(self):
        msg = String()
        msg.data = str(self.temperature_)
        self.pub_.publish(msg)

    def temperature_callback(self, msg: Float64):
        self.get_logger().info(f"{msg.data}")
        self.temperature_ = msg.data

    def start_robot_callback(self, request: SetBool.Request, response: SetBool.Response):
        if request.data:
            self.get_logger().info(f"Start the robot")
        else:
            self.get_logger().info(f"Stop the robot")
        response.success = True
        return response

def main(args=None):
    rclpy.int(args=args)
    node = MyNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()