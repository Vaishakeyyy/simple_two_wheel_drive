import rclpy
from rclpy.parameter import Parameter
from geometry_msgs.msg import Twist, TwistStamped

rclpy.init()
node = rclpy.create_node('cmd_vel_stamper',
                         parameter_overrides=[Parameter('use_sim_time', Parameter.Type.BOOL, True)])
pub = node.create_publisher(TwistStamped, '/diff_drive_base_controller/cmd_vel', 10)

def on_cmd(msg):
    out = TwistStamped()
    out.header.stamp = node.get_clock().now().to_msg()
    out.header.frame_id = 'base_footprint'
    out.twist = msg
    pub.publish(out)

node.create_subscription(Twist, '/cmd_vel', on_cmd, 10)
rclpy.spin(node)
