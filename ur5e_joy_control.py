#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Joy, JointState

class UR5eJoyControl(Node):
    def __init__(self):
        super().__init__('ur5e_joy_control')
        self.joint_pub = self.create_publisher(JointState, '/joint_states', 10)
        self.joy_sub = self.create_subscription(Joy, '/joy', self.joy_callback, 10)
        self.positions = [0.0, -1.57, 1.57, -1.57, -1.57, 0.0]
        self.speed = 0.05
        self.mode = 0  # 0: Joint1-4, 1: Joint5-6
        self.last_r_button = 0
        self.get_logger().info('UR5e Joy Control Started!')
        self.get_logger().info('R button: Switch mode')
        self.print_mode()
        
    def print_mode(self):
        if self.mode == 0:
            self.get_logger().info('MODE 0: Left Stick=J1&2, Right Stick=J3&4')
        else:
            self.get_logger().info('MODE 1: Left Stick=J5, Right Stick=J6, L1/R1=J5')
        
    def joy_callback(self, msg):
        # Rボタン（ボタン5）で軸切り替え
        if len(msg.buttons) > 5:
            if msg.buttons[5] and not self.last_r_button:
                self.mode = 1 - self.mode
                self.print_mode()
            self.last_r_button = msg.buttons[5]
        
        if self.mode == 0:
            # モード0: Joint 1-4
            self.positions[0] += msg.axes[0] * self.speed  # 左X
            self.positions[1] += msg.axes[1] * self.speed  # 左Y
            self.positions[2] += msg.axes[3] * self.speed  # 右X
            self.positions[3] += msg.axes[4] * self.speed  # 右Y
        else:
            # モード1: Joint 5-6
            self.positions[4] += msg.axes[1] * self.speed  # 左Y
            self.positions[5] += msg.axes[3] * self.speed  # 右X
            
            # L1/R1でもJoint5を操作
            if len(msg.buttons) > 4:
                if msg.buttons[4]: self.positions[4] += self.speed
        
        js = JointState()
        js.header.stamp = self.get_clock().now().to_msg()
        js.name = ['shoulder_pan_joint', 'shoulder_lift_joint', 'elbow_joint', 
                   'wrist_1_joint', 'wrist_2_joint', 'wrist_3_joint']
        js.position = self.positions
        self.joint_pub.publish(js)

def main():
    rclpy.init()
    node = UR5eJoyControl()
    rclpy.spin(node)

if __name__ == '__main__':
    main()
