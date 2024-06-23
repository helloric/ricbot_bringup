"""Start the simulated RICBot, including its robot_description,
state_publisher, nav2 and the custom ricbot.launch.py-node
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
    launch_description = []

    robot_name = LaunchConfiguration('robot_name').perform(context)

    launch_description.append(IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            find_pkg_share('ricbot_navigation') +
            '/launch/nav2_bringup.launch.py'),
        launch_arguments={
            'robot_name': robot_name,
            'autostart': 'True'
        }.items()))

    # run robot with simulation parameter
    launch_description.append(IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            find_pkg_share('ricbot_bringup') +
            '/launch/ricbot_sim.launch.py'),
        launch_arguments={
            'robot_name': robot_name
        }.items()))

    return launch_description


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument("robot_name",    default_value="eve"),
        OpaqueFunction(function=launch_setup)
    ])
