#include "rclcpp/rclcpp.hpp"

namespace my_namespace{

class MotorController : public rclcpp::Node
{
public:
    MotorController(const rclcpp::NodeOptions &options) : Node("motor_controller", options)
    {
        RCLCPP_INFO(this->get_logger(), "Hello");
    }

private:
};

} // namespace my_namespace

#include "rclcpp_components/register_node_macro.hpp"
RCLCPP_COMPONENTS_REGISTER_NODE(my_namespace::MotorController)



// int main(int argc, char **argv)
// {
//     rclcpp::init(argc, argv);
//     auto node = std::make_shared<MotorontrollerNode>();
//     rclcpp::spin(node);
//     rclcpp::shutdown();
//     return 0;
// }