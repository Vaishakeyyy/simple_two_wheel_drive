import sys, tty, termios, select
import rclpy
from rclpy.parameter import Parameter
from geometry_msgs.msg import TwistStamped

LIN, ANG = 0.3, 1.0
KEYS = {'w': (LIN, 0.0), 's': (-LIN, 0.0), 'a': (0.0, ANG), 'd': (0.0, -ANG), ' ': (0.0, 0.0)}

rclpy.init()
node = rclpy.create_node('wasd_teleop', parameter_overrides=[Parameter('use_sim_time', Parameter.Type.BOOL, True)])
pub = node.create_publisher(TwistStamped, '/diff_drive_base_controller/cmd_vel', 10)

settings = termios.tcgetattr(sys.stdin)
tty.setcbreak(sys.stdin.fileno())
lin, ang = 0.0, 0.0
print("W/S = forward/back, A/D = turn, SPACE = stop, Q = quit")

try:
    while rclpy.ok():
        if select.select([sys.stdin], [], [], 0.1)[0]:
            k = sys.stdin.read(1).lower()
            if k == 'q':
                break
            if k in KEYS:
                lin, ang = KEYS[k]
        msg = TwistStamped()
        msg.header.stamp = node.get_clock().now().to_msg()
        msg.twist.linear.x = lin
        msg.twist.angular.z = ang
        pub.publish(msg)
finally:
    pub.publish(TwistStamped())
    termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)
    rclpy.shutdown()
