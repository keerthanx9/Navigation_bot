# mod_nav

Navigation package for `mod_bot` using **ROS2 Navigation2 (Nav2)** stack.

This package depends on robot bringup (`mod_bringup`), SLAM/localization (`mod_slam`), and publishes navigation goals using RViz.

***

## 📦 Prerequisites

Before using `mod_nav`, ensure you have:

- Built the workspace: 

```bash
cd ~/mod_ws
colcon build
source install/setup.bash
```

- The robot hardware is running and communicating with ROS2 (`mod_bringup`).

- A map is available (from SLAM or a previously saved map).

***

 ## 🚀 Usage Instructions

### 1. Start Robot Bringup (on SBC / robot onboard computer)

On your SBC (Raspberry Pi):

```bash
cd ~/mod_ws
source install/setup.bash
ros2 launch mod_bringup mod_robot.launch.py
```

This launches robot description, drivers, sensors, and ROS2 control.

***

### 2. Configure SLAM Parameters (on **remote PC**)

Edit **mapper parameters** inside:

`~/mod_ws/src/mod_slam/config/mapper_params_online_async.yaml`

  

Set mode to localization:

```yaml
mode: localization
```

If continuing from a saved map:

```yaml
# Use your saved map file here
map_file_name: /home/user/mod_ws/mod_serial
# Uncomment to start at dock
map_start_at_dock: true
# map_start_pose: [0.0, 0.0, 0.0] # (alternative to start at dock)
```

> ⚠️ Remember:

>  - Keep `map_file_name`  **commented** while mapping.

>  - For localization, **uncomment** `map_file_name` and `map_start_at_dock`.

***

### 3. Run SLAM or Localization (on **remote PC**)

First terminal:

```bash
cd ~/mod_ws
source install/setup.bash
ros2 launch mod_slam mod_online_async.launch.py
```

***

### 4. Launch Navigation (Nav2) (on **remote PC**)

Open a new terminal:

```bash
cd ~/mod_ws
source install/setup.bash
ros2 launch mod_nav mod_navigation.launch.py
```

This starts the Nav2 stack with its planners and controllers.

***

### 5. Open RViz for Visualization

Open another terminal:

```bash
cd ~/mod_ws
source install/setup.bash
ros2 launch mod_nav view_robot.launch.py
```

In RViz:

- Select the **`2D Goal Pose`** tool.
- Click and drag an arrow in the map to set target position + orientation.
- The robot will autonomously navigate to the goal.

***
