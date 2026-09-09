import rclpy
import time
from rclpy.node import Node
from rclpy.action import ActionClient
from my_new_interface.action import Factorial

class FactorialActionClient(Node):
    def __init__(self, name):
        super().__init__(name)

        self.action_client = ActionClient(self, Factorial, 'factorial')

    def send_goal(self, n):
        #message
        goal_msg = Factorial.Goal()
        goal_msg.n = n 

        #wait for the server to be available
        self.action_client.wait_for_server()

        #send the goal to the server by passing a callback for the feedback
        future = self.action_client.send_goal_async(goal_msg, feedback_callback=self.get_feedback_callback)

        #server receives the goal and accepts it
        future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()

        #receives the handle of the goal and verify it 
        if not goal_handle.accepted:
            self.get_logger().info('Goal rejected')
            return 

        self.get_logger().info('Goal accepted')

        #request the result  
        future_ = goal_handle.get_result_async()

        future_.add_done_callback(self.get_result_callback)

    #print the result and close the node
    def get_result_callback(self, future):
        result = future.result().result

        self.get_logger().info('Result: {}'.format(result.n_factorial))

        rclpy.shutdown()

    #print feedback for every interation
    def get_feedback_callback(self, feedback):
        self.get_logger().info('Feedback: {}'.format(feedback.feedback.sequence_factorial_from_1_to_n))

def main(args=None):
    rclpy.init(args=args)

    factorial_action_client = FactorialActionClient('factorial_action_client_node')

    factorial_action_client.send_goal(n=3)

    rclpy.spin(factorial_action_client)

if __name__=='__main__':
    main()