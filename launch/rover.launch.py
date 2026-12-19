from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(package='rover_pilot', executable='mouse_drive',
            parameters=[{'drive_speed': 0.2, 'drive_time': 2.0}]),
        Node(package='rover_pilot', executable='telemetry'),
    ])
