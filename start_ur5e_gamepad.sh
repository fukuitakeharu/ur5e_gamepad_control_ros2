#!/bin/bash

echo "=== UR5e Gamepad Control Startup ==="
echo ""

# クリーンアップ
echo "Cleaning up..."
pkill -9 -f joint_state_publisher
pkill -9 -f joy_node
pkill -9 python3
sleep 2

# ROS2環境
source /opt/ros/jazzy/setup.bash

# ゲームパッド確認
if [ ! -e /dev/input/js0 ]; then
    echo "❌ Gamepad not found!"
    exit 1
fi

sudo chmod 666 /dev/input/js0
echo "✅ Gamepad detected"

# 起動
echo "Starting UR5e simulation..."
ros2 launch ur_description view_ur.launch.py ur_type:=ur5e gui:=false &
sleep 5

echo "Stopping joint_state_publisher..."
pkill -9 -f joint_state_publisher
sleep 2

echo "Starting joy node..."
ros2 run joy joy_node &
sleep 2

echo "Starting gamepad controller..."
python3 ~/ur5e_joy_control.py &
sleep 2

echo ""
echo "✅ System ready!"
echo "Control: Left/Right Stick for joints, L1/R1 for wrist"
echo ""
echo "Press Ctrl+C to stop all"

# 終了処理
trap 'pkill -9 -f "ros2|joy_node|python3"; exit' INT TERM
wait
