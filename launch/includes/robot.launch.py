# State publisher
from pathlib import Path
from launch import LaunchDescription
from launch.actions import OpaqueFunction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.substitutions import Command, LaunchConfiguration
from ament_index_python.packages import\
    get_package_share_directory as find_pkg_share
from launch.substitutions import EnvironmentVariable

import xacro


def launch_setup(context, *args, **kwargs):
    launch_description = []
    base = LaunchConfiguration('base').perform(context)
    sensor = LaunchConfiguration('3d_sensor').perform(context)
    robot_name = LaunchConfiguration('robot_name').perform(context)

    freq = float(LaunchConfiguration('update_rate').perform(context))

    desc_pkg_path = find_pkg_share('ricbot_description')
    robot_xacro_base = Path(str(desc_pkg_path)) / 'robots'
    robot_xacro_path = robot_xacro_base / f'{robot_name}.urdf.xacro'
    robot_description = xacro.process_file(str(robot_xacro_path))
    # Takes the description and joint angles as inputs and publishes
    # the 3D poses of the robot links
    launch_description.append(Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[
            {'use_sim_time': True},
            {'publish_frequency': freq},
            {'robot_description': robot_description.toxml()}
        ],
        # remappings=[
        #     ('/tf', ['/', robot_name, '/tf']),
        #     ('/tf_static', ['/', robot_name, '/tf_static'])]
        ))

    return launch_description


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument("base", default_value='kobuki'),
        DeclareLaunchArgument("3d_sensor", default_value='d435'),
        DeclareLaunchArgument("robot_name", default_value='eve'),
        DeclareLaunchArgument("update_rate", default_value='5.0'),
        OpaqueFunction(function=launch_setup)
    ])
