# Launch rviz2 with the configuration from the given robot name
from launch import LaunchDescription
from launch.actions import OpaqueFunction, DeclareLaunchArgument
from launch_ros.actions import Node
# from launch.substitutions import LaunchConfiguration


def launch_setup(context, *args, **kwargs):
    launch_description = []
    # robot_name = LaunchConfiguration('robot_name').perform(context)

    launch_description.append(Node(
            package='rviz2',
            executable='rviz2',
            name="rviz2",
            output='screen',
            arguments=['-d', '/rviz/ricbot.rviz'],
            # remappings=[('/tf', ['/', robot_name, '/tf']),
            #             ('/tf_static', ['/', robot_name, '/tf_static']),
            #             ('__ns', ['/', robot_name])]
    ))

    return launch_description


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument("robot_name"),
        OpaqueFunction(function=launch_setup)
    ])
