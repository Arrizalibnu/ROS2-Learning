#!/usr/bin/env python3
import rclpy
from rclpy.lifecycle import LifecycleNode, LifecycleState, TransitionCallbackReturn
from example_interfaces.msg  import Int64

class Node(LifecycleNode):
    def __init__(self):
        super().__init__("node")
        self.get_logger().info("In Constructor")
        self.pub = None
        self.timer_ = None
        
    def on_configure(self, state: LifecycleState):
        self.get_logger().info("on configure")
        self.pub = self.create_lifecycle_publisher(Int64, "number", 10)
        self.timer_ = self.create_timer(1.0, self.publish_number)
        self.timer_.cancel()
        return TransitionCallbackReturn.SUCCESS
    
    def on_cleanup(self, state: LifecycleState):
        self.get_logger().info("on cleanup")
        self.destroy_lifecycle_publisher(self.pub)
        self.destroy_timer(self.timer_)
        return TransitionCallbackReturn.SUCCESS
    
    def on_activate(self, state: LifecycleState):
        self.get_logger().info("on activate")
        self.timer_.reset()
        return super().on_activate(state)
    
    def on_deactivate(self, state: LifecycleState):
        self.get_logger().info("on deactivate")
        self.timer_.cancel()
        return super().on_deactivate(state)
    
    def on_shutdown(self, state: LifecycleState):
        self.get_logger().info("on shutdown")
        return TransitionCallbackReturn.SUCCESS
    
    def publish_number(self):
        msg = Int64()
        msg.data = 5
        self.get_logger().info("Publish number")
        self.pub.publish(msg)
    
def main(args=None):
    rclpy.init(args=args)
    node = Node()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()