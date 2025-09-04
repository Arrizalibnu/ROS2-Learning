#include "rclcpp/rclcpp.hpp"
#include "rcl_interfaces/msg/set_parameters_result.hpp"

class TestParamsCallback : public rclcpp::Node 
{
    public:
        TestParamsCallback() : Node("test_params_rclcpp")
        {
            this->declare_parameter("motor_device_port", "/dev/ttyUSB0");
            this->declare_parameter("control_loop_frequency", 100);
            this->declare_parameter("simulation_mode", false);

            motor_device_port_ = this->get_parameter("motor_device_port").as_string();
            control_loop_frequency_ = this->get_parameter("control_loop_frequency").as_int();
            simulation_mode_ = this->get_parameter("simulation_mode").as_bool();

            params_callback_handle_=this->add_on_set_parameters_callback(
                std::bind(&TestParamsCallback::paramsCallback, this, std::placeholders::_1));
        }

    private:

        rcl_interfaces::msg::SetParametersResult paramsCallback(const std::vector<rclcpp::Parameter> &params)
        {
            rcl_interfaces::msg::SetParametersResult result;
            result.successful = true;
            result.reason = "success";

            for (const auto &param: params) {
                if (param.get_name() == "control_loop_frequency") {
                    if (param.as_int()>0 && param.as_int()<=100){
                        control_loop_frequency_ = param.as_int();
                    }
                    else {
                        result.successful = false;
                        result.reason = "control loop frequency must be between 0-100";
                        return result;
                    }
                }
            }

            return result;
        }

        std::string motor_device_port_;
        int control_loop_frequency_;
        bool simulation_mode_;
        OnSetParametersCallbackHandle::SharedPtr params_callback_handle_;
};


int main(int argc, char **argv)
{
    rclcpp::init(argc, argv);
    auto node = std::make_shared<TestParamsCallback>();
    rclcpp::spin(node);
    rclcpp::shutdown();
}