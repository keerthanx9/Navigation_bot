# mod_slam

The **`mod_slam`** package provides **Simultaneous Localization and Mapping (SLAM)** capabilities for the `mod_bot` differential drive robot by launching the well-known SLAM package nodes developed by Steve Macenski.
***

## Features

- Real-time asynchronous mapping using SLAM Toolbox.
- Configurable parameters for mapping and localization.
- RViz2 support for visualization and map saving.
- Integration with keyboard or joystick teleoperation for exploring environments.

***

## Package Structure

```
mod_slam
├── config
│   └── mapper_params_online_async.yaml   # SLAM config parameters
├── launch
│   └── mod_online_async.launch.py        # Launch SLAM in async online mapping mode
├── rviz
│   └── view.rviz                         # Visualization setup
└── src, include, CMakeLists.txt, package.xml
```
***

## Usage – Indoor Mapping

### 1. Launch the robot bringup (on the SBC)

On your robot’s **SBC**, source your workspace and bring up the base system:

```bash
cd ~/mod_ws
source install/setup.bash
ros2 launch mod_bringup mod_robot.launch.py
```

***

### 2. Launch SLAM (on your PC / remote setup)

On your **PC**, source your workspace and start SLAM in asynchronous online mode:

```bash
cd ~/mod_ws
source install/setup.bash
ros2 launch mod_slam mod_online_async.launch.py
```

⚠️ Ensure your config file `mapper_params_online_async.yaml` is set to **mapping mode**:

```yaml
mode: mapping
```

***

### 3. Visualize with RViz2

In another terminal, launch the RViz configuration:

```bash
ros2 launch mod_slam view.rviz
```

***

### 4. Teleoperate the robot

Use joystick or keyboard teleop to drive the robot around the indoor environment while mapping:

```bash
# Keyboard teleop
ros2 launch mod_teleop mod_teleop_keyboard.launch.py

# OR Joystick teleop
ros2 launch mod_teleop mod_teleop_joystick.launch.py
```

> Explore the area until a clean indoor map is built.

***

### 5. Save the Map

Once mapping is complete:

1. In **RViz2**, enable the SLAM Toolbox Plugin:

```
Panels > Add New Panel > SlamToolboxPlugin > OK
```

2. In the panel:
    - Enter a map name (e.g. `indoor_map`) → click **Save Map**
    - Enter a serialized map name (e.g. `indoor_map_serial`) → click **Serial Save**

The saved maps should appear in your workspace directory.

***

## Next Steps

Now that your robot has successfully explored and created a map, you can proceed to **localization and autonomous navigation**.
➡️ Check out the [mod_nav](../mod_nav/README.md) package for details.
