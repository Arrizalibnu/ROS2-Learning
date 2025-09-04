from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    gazebo_ros_dir = get_package_share_directory('gazebo_ros')
    launch_file_dir = os.path.join(gazebo_ros_dir, 'launch')
    
    return LaunchDescription([
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([os.path.join(launch_file_dir, 'gazebo.launch.py')]),
        ),
        Node(
            package='my_gazebo_sim',
            executable='simple_controller',
            name='simple_controller',
            output='screen',
        ),
    ])
