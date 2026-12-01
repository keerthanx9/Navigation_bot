# mod_description

This package contains the URDF and visualization files for the **differential drive robot**.
It is mainly used for visualizing the robot model in **RViz2** and testing the joints and wheel movements and to run the robot state publisher.

***

## Contents

- **URDF/Xacro** files for the robot design.
- **Launch files** for visualizing the robot in RViz2 and to launch robot state publisher node.
- **Configurations** config file for rviz2.

***

## Launching the Robot Model in RViz2

### Steps to Run

1. Navigate to your workspace:

```bash
cd ~/mod_ws
```

2. Build the packages:

```bash
colcon build
```

3. Source the setup file:

```bash
source install/setup.bash
```

4. Launch the visualization:

```bash
ros2 launch mod_description view_robot.launch.py
```


This will start `robot_state_publisher` and `joint_state_publisher`along with RViz2, allowing you to visualize the robot model.
You should see your robot with all joints, links, and frames properly aligned.

***

## Enabling Interactive Joint Control (For Wheels,)

By default, the launch file uses **joint_state_publisher** (non-GUI).
If you want to **interactively control moving joints** (e.g., wheel rotation), you need to switch to **joint_state_publisher_gui**.

### Steps to Enable Joint State Publisher GUI

1. Open the file:

```
~/mod_ws/src/mod_bot/mod_description/launch/view_robot.launch.py
```

2. Edit the following sections:
*Comment out the following*:

```python
joint_state_publisher = Node(
    package='joint_state_publisher',
    executable='joint_state_publisher',
    name='joint_state_publisher',
    output='screen',
    parameters=[{'use_sim_time': LaunchConfiguration('use_sim_time')}],
)
```

and also:

```python
ld.add_action(joint_state_publisher)
```

*Uncomment the following*:

```python
joint_state_publisher_gui = Node(
    package='joint_state_publisher_gui',
    executable='joint_state_publisher_gui',
    name='joint_state_publisher_gui',
    output='screen',
    parameters=[{'use_sim_time': LaunchConfiguration('use_sim_time')}],
)
```

and:

```python
ld.add_action(joint_state_publisher_gui)
```

3. Rebuild and source again:

```bash
cd ~/mod_ws
colcon build
source install/setup.bash
```

4. Relaunch:

```bash
ros2 launch mod_description view_robot.launch.py
```


Now, a **graphical window** will pop up where you can move sliders to rotate wheels or test other joints.

![RViz2 with Joint State Publisher GUI](docs/images/rviz_with_joint_gui.png)
***

## Notes

- Use **`joint_state_publisher`** for default static visualization (lighter, faster).
- Use **`joint_state_publisher_gui`** when testing rotations and joint movements interactively.
- In RViz2, displays like **TF**, **RobotModel**, and **Axes** are added to better inspect your robot’s state.

***

## Next Steps

Now you’ve your robot setup ready with all its beautiful structure; now it’s your turn to remotely control it — refer to mod_teleoperation to play with your bot using a joystick, or if you’re a nerd who wants to control it from your keyboard itself, go ahead and try the keyboard teleop.
