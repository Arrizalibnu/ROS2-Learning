cmake_minimum_required(VERSION 3.8)
project(component_tutorial_cpp)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(rclcpp_components REQUIRED)

add_library(motor_controller_component SHARED src/component_test.cpp)
ament_target_dependencies(motor_controller_component rclcpp rclcpp_components)
rclcpp_components_register_nodes(motor_controller_component "my_namespace::MotorController")

install(TARGETS
  motor_controller_component
  ARCHIVE DESTINATION lib 
  LIBRARY DESTINATION lib 
  RUNTIME DESTINATION bin 
  # if add more ament_target, add more in TARGET install justlike above
)

ament_package()
