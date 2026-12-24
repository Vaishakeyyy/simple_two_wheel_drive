import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, ExecuteProcess
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    ws = '/home/vaishakeyyy/amr_ws'

    nav2 = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(
            get_package_share_directory('nav2_bringup'), 'launch', 'bringup_launch.py')),
        launch_arguments={
            'map': ws + '/maps/room_map.yaml',
            'params_file': ws + '/src/my_amr_ws/config/nav2_params.yaml',
            'use_sim_time': 'true',
        }.items())

    # Nav2 publishes Twist on /cmd_vel, the controller wants TwistStamped
    stamper = ExecuteProcess(cmd=['python3', ws + '/cmd_vel_stamper.py'], output='screen')

    return LaunchDescription([nav2, stamper])