import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    urdf_path = '/home/vaishakeyyy/amr_ws/src/my_amr_ws/urdf/custom_amr.urdf'
    with open(urdf_path, 'r') as f:
        robot_desc = f.read()
    
    rsp = Node(package='robot_state_publisher', executable='robot_state_publisher', output='screen', parameters=[{'robot_description': robot_desc, 'use_sim_time': True}])
    gazebo = IncludeLaunchDescription(PythonLaunchDescriptionSource([os.path.join(get_package_share_directory('ros_gz_sim'), 'launch'), '/gz_sim.launch.py']), launch_arguments={
    'gz_args': '-r /home/vaishakeyyy/amr_ws/src/my_amr_ws/worlds/simple_room.sdf'
}.items())
    spawn = Node(package='ros_gz_sim', executable='create', arguments=['-topic', '/robot_description', '-name', 'my_custom_amr', '-z', '0.5'], output='screen')
    c1 = Node(package='controller_manager', executable='spawner', arguments=['joint_state_broadcaster', '--controller-manager', '/controller_manager'], parameters=[{'use_sim_time': True}])
    c2 = Node(package='controller_manager', executable='spawner', arguments=['diff_drive_base_controller', '--controller-manager', '/controller_manager'], parameters=[{'use_sim_time': True}])
    odom_relay = Node(
        package='topic_tools',
        executable='relay',
        name='odom_relay',
        arguments=[
            '/diff_drive_base_controller/odom',
            '/odom'
        ],
        parameters=[{'use_sim_time': True}],
        output='screen'
)
    bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock',
            '/scan@sensor_msgs/msg/LaserScan@gz.msgs.LaserScan',
            '/scan/points@sensor_msgs/msg/PointCloud2[gz.msgs.PointCloudPacked',
            '/camera/depth/image_raw@sensor_msgs/msg/Image@gz.msgs.Image'
        ],
        output='screen',
        parameters=[{'use_sim_time': True}]
    )
    
    return LaunchDescription([rsp, gazebo, spawn, c1, c2, bridge, odom_relay])
