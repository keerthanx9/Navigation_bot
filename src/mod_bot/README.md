
# mod_bot

## Description
mod_bot is a differential drive robot designed for autonomous indoor navigation, Teleoperation, Indoor Mapping, Localization and Navigation tasks.  
This repository contains both the robot’s hardware description and the software stack required to run it on an SBC (i.e, Raspberry Pi) and a PC.

![mod_bot](mod_ws/src/diffdrive_arduino/doc/diffbot.png)

---

## Packages Overview

- [**diffdrive_arduino**](./diffdrive_arduino) – Hardware Interface 
- [**mod_bringup**](./mod_bringup) – Launch files and configuration for bringing up the robot and its sensors.  
- [**mod_control**](./mod_control) – Launch files and configuration for launching control manager and controllers.
- [**mod_description**](./mod_description) – Robot URDF/Xacro descriptions including sensors.
- [**mod_nav**](./mod_nav) – Launch files and configuration for path planning and autonomous navigation using Nav2.  
- [**mod_slam**](./mod_slam) – Launch files and configuration for mapping and localization using SLAM Toolbox  
- [**mod_teleop**](./mod_teleop) – Launch files and configuration for Teleoperation using keyboard or joystick.  

---

## Robot Assembly
The physical robot requires assembling the chassis, motors, sensors (RPLidar, Camera), and SBC.  
Refer to the **robot assembly documentation** inside the `mod_docs` package for detailed hardware lists and step-by-step assembly instructions.

---

## Software Setup

The setup is divided into two environments:  

1. **PC (Development Machine)** – For building, visualization (RViz), and Teleoperation.  
2. **SBC (On-Robot Computer)** – For running ROS2 nodes and hardware drivers.  

### Prerequisites
- Ubuntu 22.04 LTS  Desktop version in PC
- Ubuntu 22.04 LTS Server version in SBC
- [ROS2 Humble](https://docs.ros.org/en/humble/Installation.html)  
- `colcon` build system  
- `rosdep` for dependency installation  
---

## Robot Setup & Build


### Create workspace
```bash
mkdir -p ~/mod_ws/src
```
### Clone this repository
```bash
cd ~/mod_ws/src
git clone https://github.com/Ak-wagle/mod_bot.git
```
### Install dependencies
```bash
cd ~/mod_ws
rosdep install --from-paths src --ignore-src -r -y
```

### Build
```bash
colcon build --symlink-install
```
### Source the workspace
```bash
source install/setup.bash
```

## Usage

### 1. Teleoperation - [Teleop-usage](https://github.com/Ak-wagle/mod_bot/tree/main/mod_teleop)
### 2. Mapping (SLAM) - [Mapping-usage](https://github.com/Ak-wagle/mod_bot/tree/main/mod_slam)
### 3. Navigation (Goal Pose) - [Nav-usage](https://github.com/Ak-wagle/mod_bot/tree/main/mod_nav)


## Final Notes
- Simulation support is **work in progress** and will be added in future updates.  
- This repository is inspired by and references the following robots/projects:  
  - [Articubot One](https://github.com/ArticulatedRobotics/articubot_one)  
  - [Andino](https://github.com/Ekumen-OS/andino)  
  - [TurtleBot3](https://emanual.robotis.com/docs/en/platform/turtlebot3/overview/)  
  - [TurtleBot4](https://turtlebot.github.io/turtlebot4-user-manual/)  
  - [Husarion Robots](https://husarion.com/)  

---
