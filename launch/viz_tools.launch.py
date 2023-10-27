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

    # run rviz
    launch_description.append(IncludeLaunchDescription(
        PythonLaunchDescriptionSource(find_pkg_share(
            'ricbot_bringup') + '/launch/includes/rviz_minimal.launch.py'),
        launch_arguments={
            'robot_name': LaunchConfiguration('robot_name').perform(context)
        }.items()))
    # TODO: run rqt_twist control

    return launch_description


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument("robot_name",    default_value="eve"),
        OpaqueFunction(function=launch_setup)
    ])