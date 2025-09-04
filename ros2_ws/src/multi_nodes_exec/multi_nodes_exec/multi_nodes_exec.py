#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.callback_groups import ReentrantCallbackGroup, MutuallyExclusiveCallbackGroup
from rclpy.executors import SingleThreadedExecutor, MultiThreadedExecutor
import time

class Node1(Node):
    def __init__(self):
        super().__init__("node_1")
        self.cb_group = ReentrantCallbackGroup()
        # self.cb_group = MutuallyExclusiveCallbackGroup()
        self.timer_1 = self.create_timer(1.0, self.timer1_callback, self.cb_group)

    def timer1_callback(self):
        time.sleep(2)
        self.get_logger().info("cb 1")

class Node2(Node):
    def __init__(self):
        super().__init__("node_2")
        self.cb_group = ReentrantCallbackGroup()
        self.timer_2 = self.create_timer(1.0, self.timer2_callback, self.cb_group)

    def timer2_callback(self):
        time.sleep(2)
        self.get_logger().info("cb 2")
        
def main(args=None):
    rclpy.init(args=args)
    node1 = Node1()
    node2 = Node2()

    ## Uncomment if you using Single Thread Executor
    # executor = SingleThreadedExecutor()
    # executor.add_node(node1)
    # executor.add_node(node2)
    # executor.spin()

    ## Uncomment if you using Multi Thread Executor
    executor = MultiThreadedExecutor()
    executor.add_node(node1)
    executor.add_node(node2)
    executor.spin()
    
    rclpy.shutdown()

if __name__ == "__main__":
    main()
