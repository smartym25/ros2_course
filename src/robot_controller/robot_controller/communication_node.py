#dependencies
import rclpy
import json
import serial
from my_new_interface.msg import Distance
from rclpy.node import Node

#classes for nodes
class CommunicationNode(Node):
    def __init__(self, name):
        #parent class constructor
        super().__init__(name)

        #create publisher
        self.publisher = self.create_publisher(Distance, f'{name}/sensor_data', 10)

        #open the communication port
        self.serial_port = serial.Serial('/dev/ttyACM0', 115200)

        #process the data receiving through the port 
        self.timer = self.create_timer(0.1, callback=self.read_serial_data)

    def read_serial_data(self):

        #reset the input buffer and then read a new line full with new data
        self.serial_port.reset_input_buffer()

        data = self.serial_port.readline().decode().strip()

        try:
            if data:
                data_dict = json.loads(data)

                msg = Distance()

                msg.measurement = float(data_dict['measurement'])
                msg.unit = data_dict['unit']
                msg.device_id = data_dict['device_id']

                self.publisher.publish(msg)
  
        except json.decoder.JSONDecodeError:
            #self.get_logger().error('JSONDecodeError')
            pass

#functions
def main(args=None):

    rclpy.init(args=args)

    communication_node = CommunicationNode('comm_node')

    #countinuing terminal
    rclpy.spin(communication_node)

    rclpy.shutdown()

#execute the function in the terminal 
if __name__== "__main__":
    main()