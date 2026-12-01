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

    ''' Directory Paths '''
    description_pkg = get_package_share_directory('mod_description')
    rsp_launch = PathJoinSubstitution([description_pkg, 'launch', 'mod_robot_state_publisher.launch.py'])

    ''' Robot State Publisher (RSP) '''
    # Include the robot state publisher launch file          
    rsp = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(rsp_launch),
        launch_arguments={
            'use_sim_time': LaunchConfiguration('use_sim_time'),
            'model': LaunchConfiguration('model')
        }.items()
    )

    ''' Joint State Publisher '''
    # This node publishes the joint states of the robot
    # It is useful for visualizing the robot in RViz
    # and for simulating joint movements by providing fake joint states in case of not using a real robot.
    # In real robot the controller will publish the joint states.

    # joint_state_publisher = Node(
    #     package='joint_state_publisher',
    #     executable='joint_state_publisher',
    #     name='joint_state_publisher',
    #     output='screen',
    #     parameters=[{'use_sim_time': LaunchConfiguration('use_sim_time')}],
    # )

    # Use this for interactive joint sliders (GUI)
    joint_state_publisher_gui = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        name='joint_state_publisher_gui',
        output='screen',
        parameters=[{'use_sim_time': LaunchConfiguration('use_sim_time')}],
    )

    ''' RViz Configuration and Node '''
    rviz_config_file = PathJoinSubstitution([description_pkg, 'rviz', 'view_robot.rviz'])

    rviz = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['-d', rviz_config_file],
        output='screen'
    )

    ''' Final Launch '''
    ld = LaunchDescription(declared_arguments)
    ld.add_action(rsp)
    # ld.add_action(joint_state_publisher)
    ld.add_action(joint_state_publisher_gui)  # Uncomment to use GUI for joint state publisher
    ld.add_action(rviz)

    return ld
