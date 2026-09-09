#dependencies
import rclpy
from rclpy.node import Node

#classes for nodes
class CustomNode(Node):
    def __init__(self, name):
        super().__init__(name)

        self.create_timer(1, callback=self.callback)

    def callback(self):
        self.get_logger().info('Hello!')

#functions
def main(args=None):

    rclpy.init(args=args)

    node = CustomNode('example_node_name')

    #countinuing terminal
    rclpy.spin(node)

    rclpy.shutdown()

#execute the function in the terminal 
if __name__== "__main__":
    main()