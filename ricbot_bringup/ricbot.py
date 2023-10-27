#! /usr/bin/env python
import rclpy
from rclpy.node import Node


class RicBotNode(Node):
    def __init__(self):
        super().__init__('ric_bot_node')
        self.get_logger().info('🤖 RICBot ROS2 node started 🥳', )

    def spin(self):
        while rclpy.ok():
            rclpy.spin_once(self)


def main(args=None):
    rclpy.init(args=args)
    node = RicBotNode()
    # has to be spin once, otherwise server breaks after one use
    node.spin()


if __name__ == '__main__':
    main()
