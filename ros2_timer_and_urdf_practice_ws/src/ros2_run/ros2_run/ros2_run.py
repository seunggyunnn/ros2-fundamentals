import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class HelloRos2(Node):
    def __init__(self):
        super().__init__('hello_node')
        self.timer = self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        self.get_logger().info('Hello, ROS2!')
        

def main(args=None):
    rclpy.init(args=args)
    node = HelloRos2()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()

if __name__ == '__main__':
    main()
