from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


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
            'model',
            default_value='robot.urdf.xacro',
            description='URDF/Xacro file to load'
        )
    )

    ''' Paths and Includes '''
    description_pkg = get_package_share_directory('mod_description')
    control_pkg = get_package_share_directory('mod_control')
    bringup_pkg = get_package_share_directory('mod_bringup')

    rsp_launch = PathJoinSubstitution([description_pkg, 'launch', 'mod_robot_state_publisher.launch.py'])
    control_launch = PathJoinSubstitution([control_pkg, 'launch', 'mod_control.launch.py'])
    rplidar_launch = PathJoinSubstitution([bringup_pkg, 'launch', 'mod_rplidar.launch.py'])

    twist_mux_params = PathJoinSubstitution([get_package_share_directory('mod_bringup'), 'config', 'twist_mux.yaml'])

    ''' Robot State Publisher '''
    rsp = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(rsp_launch),
        launch_arguments={
            'use_sim_time': LaunchConfiguration('use_sim_time'),
            'model': LaunchConfiguration('model'),
        }.items()
    )

    ''' Twist Mux Node '''
    twist_mux = Node(
        package='twist_mux',
        executable='twist_mux',
        name='twist_mux',
        parameters=[twist_mux_params],
        remappings=[('/cmd_vel_out', '/cmd_vel')]
    )

    ''' Robot Control '''
    control = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(control_launch),
        launch_arguments={
            'use_sim_time': LaunchConfiguration('use_sim_time'),
        }.items()
    )

    ''' RPLidar Launch '''
    rplidar = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(rplidar_launch),
        launch_arguments={
            'use_sim_time': LaunchConfiguration('use_sim_time'),
        }.items()
    )

    ''' Launch Description '''
    ld = LaunchDescription(declared_arguments)
    ld.add_action(rsp)
    ld.add_action(twist_mux)
    ld.add_action(control)
    ld.add_action(rplidar)

    return ld
