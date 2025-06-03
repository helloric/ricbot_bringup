from launch import LaunchDescription
from launch.actions import \
    IncludeLaunchDescription, DeclareLaunchArgument, \
    OpaqueFunction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node, ComposableNodeContainer
from launch_ros.descriptions import ComposableNode
from ament_index_python.packages import \
    get_package_share_directory as find_pkg_share


def launch_setup(context, *args, **kwargs):
    launch_description = []
    lidar = LaunchConfiguration('lidar').perform(context)
    camera = LaunchConfiguration('realsense_camera').perform(context)
    # robot_name = LaunchConfiguration('robot_name').perform(context)

    # 360 lidar scan driver
    if lidar in [True, 'True', 'true']:
        # node needs to be started directly,
        # timeout if rplidar.launch.py is used
        lidar_usb = LaunchConfiguration('lidar_usb').perform(context)
        launch_description.append(Node(
            name='rplidar_composition',
            package='rplidar_ros',
            executable='rplidar_composition',
            output='screen',
            parameters=[
                {'serial_port': lidar_usb},
                {'serial_baudrate': 115200},  # A1 / A2
                # 'serial_baudrate': 256000, # A3
                {'frame_id': 'laser'},
                {'inverted': False},
                {'angle_compensate': True},
            ]))

    # realsense camera driver
    if camera  in [True, 'True', 'true']:
        LogInfo(
            msg=f"Value of camera: {camera}"
        )

        launch_description.append(IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                find_pkg_share('realsense2_camera') + '/launch/rs_launch.py'),
            launch_arguments={
                'camera_name': 'camera',
                'tf_prefix': 'camera',
                'device_type': 'd435',
                'enable_pointcloud': 'true',
                'depth_fps': '6.0',
                'color_fps': '15.0',
                'enable_infra1': 'false',
                'enable_infra2': 'false',
                'enable_fisheye1': 'false',
                'enable_fisheye2': 'false',
                'depth_width': '640',
                'depth_height': '360',
                'color_width': '640',
                'color_height': '480',
                'initial_reset': 'true'
            }.items()))

    # kobuki drivers
    serial = LaunchConfiguration('kobuki_usb').perform(context)
    kobuki_node = ComposableNode(
        package='kobuki_node',
        name='kobuki_ros_node',
        plugin='kobuki_node::KobukiRos',
        parameters=[
            {'device_port': serial},
            {'base_frame': 'base_footprint'}
        ],
        # remappings=[
        #     ('/tf', ['/', robot_name, '/tf']),
        #     ('/tf_static', ['/', robot_name, '/tf_static'])
        # ],
        #     ('mobile_base/odom', 'odom'),
        #     ('mobile_base/enable', 'enable'),
        #     ('mobile_base/disable', 'disable'),
        #     ('mobile_base/joint_states', 'joint_states'),
        )

    kobuki_auto_docking_node = ComposableNode(
        package='kobuki_auto_docking',
        plugin='kobuki_auto_docking::AutoDockingROS',
        name='kobuki_auto_docking')

    # packs to the container
    launch_description.append(ComposableNodeContainer(
        name='mobile_base_container',
        namespace='',
        package='rclcpp_components',
        executable='component_container',
        composable_node_descriptions=[
            kobuki_node,
            kobuki_auto_docking_node],
        output='both',
    ))

    # bumper to pointcloud
    # launch_description.append(Node(
    #     package='kobuki_bumper2pc',
    #     executable='kobuki_bumper2pc',
    #     output='screen',
    #     parameters=[{'pointcloud_radius': '0.24'}],
    #     remappings=[
    #         ('bumper2pointcloud/pointcloud',
    #          'mobile_base/sensors/bumper_pointcloud'),
    #         ('bumper2pointcloud/core_sensors',
    #           'mobile_base/sensors/core')]))

    return launch_description


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument("realsense_camera",     default_value="False"),
        DeclareLaunchArgument("lidar",      default_value="True"),
        DeclareLaunchArgument("depthcloud", default_value="True"),
        DeclareLaunchArgument("webcam",     default_value="True"),
        DeclareLaunchArgument("kobuki_usb"),
        DeclareLaunchArgument("lidar_usb"),
        DeclareLaunchArgument("robot_name"),

        OpaqueFunction(function=launch_setup)
    ])
