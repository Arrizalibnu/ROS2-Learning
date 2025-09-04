cmake_minimum_required(VERSION 3.8)
project(tutorials_cpp)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(rcl_interfaces REQUIRED)

# === Tambahkan bagian ini untuk build executable ===
add_executable(params_callback src/params_callback.cpp)
ament_target_dependencies(params_callback rclcpp rcl_interfaces)

install(TARGETS
  params_callback
  DESTINATION lib/${PROJECT_NAME}
)

# ===================================================

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  set(ament_cmake_copyright_FOUND TRUE)
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()
