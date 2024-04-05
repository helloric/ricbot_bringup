"""Start the simulated RICBot, including its robot_description,
state_publisher and the custom ricbot.launch.py-node
"""
from launch import LaunchDescription
from launch.actions import OpaqueFunction
from launch.launch_description_sources import PythonLaunchDescriptionSource, FrontendLaunchDescriptionSource
from launch_ros.actions import Node, PushRosNamespace
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from ament_index_python.packages import get_package_share_directory as find_pkg_share
import os


def launch_setup(context, *args, **kwargs):
    launch_description = [
        DeclareLaunchArgument(
            'use_sim_time',
            default_value='true',
            description='Use simulation (Gazebo) clock if true'),
        # simple node with own Python 3 code
        Node(
            package='ricbot_bringup',
            namespace='ricbot',
            executable='ricbot',
            name='ricbot'
        )
    ]

    # upload robot description
    # TODO: move to robot.launch.py?
    launch_description.append(IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            find_pkg_share('ricbot_bringup') +
            '/launch/includes/robot.launch.py'),
        launch_arguments={
            'base': LaunchConfiguration('base').perform(context),
            '3d_sensor': LaunchConfiguration('3d_sensor').perform(context),
            'robot_name': LaunchConfiguration('robot_name').perform(context),
            'update_rate': LaunchConfiguration('update_rate').perform(context)
        }.items()))
    
    # TODO: pose-provider?
    # TODO: ricbot_navigation/launch/move_base.launch.py -> nav2_bringup
    # TODO: ricbot_bringup/launch/includes/mobile_base.launch.py -> cmd_vel_mux
    # TODO: launch simulated kobuki-node
    return launch_description


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument("simulation",    default_value="true"),
        DeclareLaunchArgument("base",          default_value="kobuki"),
        DeclareLaunchArgument("3d_sensor",     default_value="d435"),
        DeclareLaunchArgument("robot_name",    default_value="eve"),
        DeclareLaunchArgument("update_rate",   default_value="5.0"),
        OpaqueFunction(function=launch_setup)
    ])