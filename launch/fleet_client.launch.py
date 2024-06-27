#! /usr/bin/env python3
from pathlib import Path
from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import\
    get_package_share_directory as find_pkg_share


def generate_launch_description():
    bringup_path = find_pkg_share('ricbot_bringup')
    robot_config_file = Path(str(bringup_path)) / 'config' / 'ricbot.yml'

    return LaunchDescription([
        Node(
            package='fleet_client_bringup',
            executable='start_fleet_client',
            name='fleet_client',
            parameters=[
                {'agent_id': 'ricbot_sim'},
                # {'com': 'grpc'},
                # {'uri': 'fleet-manager:50051'},
                {'com': 'websocket'},
                {'uri': 'ws://fleet-manager:8000/agent'},
                {'robot_config': str(robot_config_file)}
            ]
        )
    ])