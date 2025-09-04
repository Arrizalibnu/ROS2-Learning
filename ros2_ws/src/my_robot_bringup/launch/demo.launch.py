from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    id = LaunchDescription()

    talker_node = Node(
        package="demo_nodes_cpp",
        executable="talker",
        name="my_talker",
        remappings= [
            ("chatter", "my_chatter")
        ],
        parameters= [
            {"param_name": "value"},
            {"param2": 19}
        ]
    )
    
    listener_node = Node(
        package="demo_nodes_cpp",
        executable="listener",
        remappings= [
            ("chatter", "my_chatter")
        ]
    )

    id.add_action(talker_node)
    id.add_action(listener_node)

    return id