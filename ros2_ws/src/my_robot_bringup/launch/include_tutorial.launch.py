from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
import os
# from launch_xml.launch_description_sources import XMLLaunchDescriptionSource
# from launch_yaml.launch_description_sources import YAMLLaunchDescriptionSource
from ament_index_python import get_package_share_directory

def generate_launch_description():
    ld = LaunchDescription()

    other_launch_file = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(get_package_share_directory("my_robot_bringup"),
                         "launch/demo.launch.py")
        )
    )

    ld.add_action(other_launch_file)
    return ld