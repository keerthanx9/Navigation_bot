from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, PathJoinSubstitution, LaunchConfiguration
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

    # Robot Description Argument specifically proccessed like this for using it with control pkg as well

    declared_arguments.append(
        DeclareLaunchArgument(
            'robot_description',
            default_value=Command([
                'xacro ',
                PathJoinSubstitution([
                    get_package_share_directory('mod_description'),
                    'urdf',
                    LaunchConfiguration('model')
                ])
            ]),
            description='Robot description generated from URDF/Xacro'
        )
    )

    # ---------------- Not Required for now ---------------
    # declared_arguments.append(
    #     DeclareLaunchArgument(
    #         'namespace',
    #         default_value='',
    #         description='Robot namespace'
    #     )
    # )

    ''' Directory Paths '''
    pkg_description = get_package_share_directory('mod_description')
    xacro_file = PathJoinSubstitution([pkg_description, 'urdf', LaunchConfiguration('model')])

    ''' Robot State Publisher (RSP) '''
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[
            {'use_sim_time': LaunchConfiguration('use_sim_time'),
             'robot_description': LaunchConfiguration('robot_description'),
             }],
        output='screen',
        # namespace=LaunchConfiguration('namespace'),
        emulate_tty=True,
        remappings=[
            ('/tf', 'tf'),
            ('/tf_static', 'tf_static'),
        ]
    )

    ''' Final Launch '''
    ld = LaunchDescription(declared_arguments)
    ld.add_action(robot_state_publisher)

    return ld
