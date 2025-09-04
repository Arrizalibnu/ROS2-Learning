import rclpy
from rclpy.node import Node
from rclpy.parameter import Parameter
from rcl_interfaces.msg import SetParametersResult

class ParamsCallbackNode(Node):
    def __init__(self):
        super().__init__('params_callback_rclpy')
        self.declare_parameter('camera_device_port', '/dev/ttyACM0')
        self.declare_parameter('simulation_mode', False)
        self.declare_parameter('battery_percentage_warning', 15.0)

        self.camera_device_port_ = self.get_parameter('camera_device_port').value
        self.simulation_mode_ = self.get_parameter('simulation_mode').value
        self.battery_percentage_warning_ = self.get_parameter('battery_percentage_warning').value

        self.add_on_set_parameters_callback(self.param_callback)

    def param_callback(self, params: list[Parameter]):
        for param in params:
            if param.name == 'battery_percentage_warning':
                if param.value >= 0 and param.value <= 100.0:
                    self.get_logger().info("changed param value")
                    self.battery_percentage_warning_ = param.value
                else:
                    self.get_logger().warn("Could not change param value, should be between 0-100")
            # print(vars(param))
                    return SetParametersResult(successful=True)


def main(args=None):
    rclpy.init(args=args)
    node = ParamsCallbackNode()
    rclpy.spin(node)
    rclpy.shutdown()