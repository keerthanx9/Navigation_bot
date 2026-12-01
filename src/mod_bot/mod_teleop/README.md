# mod_teleop
This package provides teleoperation utilities for the differential drive robot, enabling control via keyboard (and joystick). It complements the visualization workflow by sending velocity commands to move the robot.

***

## Contents

1. Launch Files
2. Configuration Files

***

## Building the Workspace

1. Navigate to the workspace:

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

***
## Launching Teleoperation

### 1) Start Robot Bringup

Launch the core robot stack so that teleop can send velocity commands to the robot:

```bash
ros2 launch mod_bringup mod_robot.launch.py
```

This should bring up the robot nodes required for control (i.e, controllers, state publishers, and hardware interface).

***

### 2) Start Keyboard Teleoperation

In a new terminal, source the workspace and launch the keyboard teleop:

```bash
cd ~/mod_ws
source install/setup.bash
ros2 launch mod_teleop mod_teleop_keyboard.launch.py
```

This starts `teleop_twist_keyboard` through the provided launch file and publishes `geometry_msgs/Twist` messages on `/cmd_vel` topic.

Important:

- Keep the terminal window with the teleop keyboard in focus (cursor active in that terminal). If the terminal loses focus, keystrokes won’t be captured, and the robot will not move.

Typical keys:

- Movement: 
	- i/,               -->        (forward/back)
	- j/l               -->        (left/right turn)
	- u/o/m/.     -->        (for arc turns)

- Speed scaling: q/z (linear), w/x (angular)

- Use Ctrl+C to stop the teleop node.

***

## Notes

- Keyboard teleop publishes to /cmd_vel; confirm your robot stack consumes this topic. Validate using `rqt_graph`

- Ensure no other node simultaneously publishes to /cmd_vel to avoid command conflicts.

- Terminal focus matters: the teleop window must remain active to receive input.

***

## Joystick Teleoperation

- Joystick support is currently a work in progress.

- A future launch file and configuration will enable joystick control.

- For now, use the keyboard teleop workflow described above.

***

## Troubleshooting

- Robot not moving:
- Verify bringup is running and /cmd_vel is connected to your controller.
- Echo /cmd_vel to confirm messages:

```bash
ros2 topic echo /cmd_vel
```

- Keep the teleop terminal focused; otherwise, keystrokes won’t register.
- Build/source issues:
	Rebuild and re-source

```bash
cd ~/mod_ws
colcon build
source install/setup.bash
```

***
