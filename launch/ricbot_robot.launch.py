"""Start the simulated RICBot, including its robot_description,
state_publisher, nav2, the custom ricbot.launch.py-noe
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
    robot_name = LaunchConfiguration('robot_name').perform(context)
    simulation = LaunchConfiguration('simulation').perform(context)

    launch_description = [
        DeclareLaunchArgument(
            'use_sim_time',
            default_value=simulation,
            description='Use simulation (Gazebo) clock if true'),
        Node(
            package='ricbot_bringup',
            namespace=robot_name,
            executable='ricbot',
            name='ricbot'
        )
    ]

    # load all drivers for the hardware
    launch_description.append(IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            find_pkg_share('ricbot_bringup') +
            '/launch/includes/drivers.launch.py'),
        launch_arguments={
            'xbox': LaunchConfiguration('xbox').perform(context),
            'position': LaunchConfiguration('position').perform(context),
            'camera': LaunchConfiguration('camera').perform(context),
            'laser': LaunchConfiguration('laser').perform(context),
            'depthcloud': LaunchConfiguration('depthcloud').perform(context),
            'rgb_camera': LaunchConfiguration('rgb_camera').perform(context),
            'serialport': LaunchConfiguration('serialport').perform(context),
            'robot_name': robot_name
        }.items()))

    # upload robot description
    launch_description.append(IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            find_pkg_share('ricbot_bringup') +
            '/launch/includes/robot.launch.py'),
        launch_arguments={
            'base': LaunchConfiguration('base').perform(context),
            '3d_sensor': LaunchConfiguration('3d_sensor').perform(context),
            'robot_name': robot_name,
        }.items()))
    # just publish launch description and robot_state_publisher
    return launch_description


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument("xbox",       default_value="False"),
        DeclareLaunchArgument("frontend",   default_value="True"),
        DeclareLaunchArgument("drivers",    default_value="True"),
        DeclareLaunchArgument("position",   default_value="True"),
        DeclareLaunchArgument("camera",     default_value="True"),
        DeclareLaunchArgument("laser",      default_value="True"),
        DeclareLaunchArgument("depthcloud", default_value="True"),
        DeclareLaunchArgument("rgb_camera", default_value="False"),

        DeclareLaunchArgument("simulation",    default_value="False"),
        DeclareLaunchArgument("base",          default_value="kobuki"),
        DeclareLaunchArgument("3d_sensor",     default_value="d435"),
        DeclareLaunchArgument("robot_name",    default_value="green"),

        DeclareLaunchArgument("serialport", default_value='/dev/ttyUSB0'),

        OpaqueFunction(function=launch_setup)
    ])
