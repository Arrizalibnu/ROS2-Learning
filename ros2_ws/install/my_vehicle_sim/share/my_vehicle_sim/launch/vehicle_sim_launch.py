import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    pkg_gazebo_ros = get_package_share_directory('gazebo_ros')
    world_file_name = 'simple_world.sdf'
    world = os.path.join(get_package_share_directory('my_vehicle_sim'), 'worlds', world_file_name)
    
    launch_file_dir = os.path.join(pkg_gazebo_ros, 'launch')
    
    return LaunchDescription([
        DeclareLaunchArgument(
            'world',
            default_value=world,
            description='SDF world file'),
        
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([launch_file_dir, '/gazebo.launch.py']),
            launch_arguments={'world': LaunchConfiguration('world')}.items(),
        ),
    ])
