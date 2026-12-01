from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, RegisterEventHandler, TimerAction
from launch_ros.actions import Node
from launch.event_handlers import OnProcessStart
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution, Command
from launch_ros.substitutions import FindPackageShare
from launch_ros.parameter_descriptions import ParameterValue

def generate_launch_description():

    # Arguments
    declared_arguments = [
        DeclareLaunchArgument(
            "use_sim_time",
            default_value="false",
            description="Use simulation (Gazebo) clock if true",
        )
    ]

    # Robot description (from xacro)
    robot_description_content = Command([
        "xacro ",
        PathJoinSubstitution([
            FindPackageShare("mod_description"),
            "urdf",
            "robot.urdf.xacro"
        ])
    ])
    robot_description = {"robot_description": ParameterValue(robot_description_content, value_type=str)}

    # Controller Manager
    control_pkg = FindPackageShare("mod_control")
    controller_manager = Node(
        package="controller_manager",
        executable="ros2_control_node",
        parameters=[
            {"use_sim_time": LaunchConfiguration("use_sim_time")},
            robot_description,
            PathJoinSubstitution([control_pkg, "config", "mod_controllers.yaml"])
        ],
        output="screen",
        emulate_tty=True,
        remappings=[
            ('/diff_drive_controller/cmd_vel', '/cmd_vel'),             # This remapping is used if use_stamped_vel param is true
            ('/diff_drive_controller/cmd_vel_unstamped', '/cmd_vel'),   # This remapping is used if use_stamped_vel param is false
            ('/diff_drive_controller/cmd_vel_out', '/cmd_vel_out'),     # This remapping is used if publish_limited_velocity param is true
            ('/diff_drive_controller/odom', '/odom'),
        ],
    )

    # Spawners
    joint_state_broadcaster_spawner = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["joint_state_broadcaster", "--controller-manager", "/controller_manager"],
        output="screen",
        emulate_tty=True,
    )

    diff_drive_controller_spawner = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["diff_drive_controller", "--controller-manager", "/controller_manager"],
        output="screen",
        emulate_tty=True,
    )

    delayed_controller_manager = TimerAction(period=3.0, actions=[controller_manager])

    # Event handlers: wait for controller_manager
    delayed_jsb_spawner = RegisterEventHandler(
        OnProcessStart(target_action=controller_manager, on_start=[joint_state_broadcaster_spawner])
    )

    delayed_diff_spawner = RegisterEventHandler(
        OnProcessStart(target_action=controller_manager, on_start=[diff_drive_controller_spawner])
    )

    # Final Launch Description
    ld = LaunchDescription(declared_arguments)
    ld.add_action(delayed_controller_manager)
    ld.add_action(delayed_jsb_spawner)
    ld.add_action(delayed_diff_spawner)
    return ld
