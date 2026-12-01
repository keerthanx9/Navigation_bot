from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from ament_index_python.packages import get_package_share_directory
from launch_ros.actions import Node


def generate_launch_description():

    ''' Launch Arguments '''    
    declared_arguments = []
    declared_arguments.append(
        DeclareLaunchArgument(
            'use_sim_time',
            default_value='false',
            description='Use simulation (Gazebo) clock if true'
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            'params_file',
            default_value=PathJoinSubstitution([
                get_package_share_directory('mod_nav'),
                'config',
                'nav2_params.yaml'
            ]),
            description='Full path to the ROS2 parameters file for Nav2'
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            'map',
            default_value='',
            description='Full path to map yaml file (leave empty for SLAM mode)'
        )
    )

    ''' Navigation Stack Launch '''
    nav2_bringup_dir = get_package_share_directory('nav2_bringup')
    navigation_launch = PathJoinSubstitution([nav2_bringup_dir, 'launch', 'navigation_launch.py'])

    nav2 = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(navigation_launch),
        launch_arguments={
            'use_sim_time': LaunchConfiguration('use_sim_time'),
            'params_file': LaunchConfiguration('params_file'),
            'map': LaunchConfiguration('map'),
        }.items()
    )

    ''' Launch Description '''
    ld = LaunchDescription(declared_arguments)
    ld.add_action(nav2)

    return ld
