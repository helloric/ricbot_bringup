from launch_ros.actions import Node
from launch import LaunchDescription


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='ricbot_bringup',
            namespace='ricbot',
            executable='ricbot_bringup_node',
            name='ricbot'
        )
    ])
