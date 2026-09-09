from launch import LaunchDescription
from launch_ros.actions import Node 
from launch.actions import DeclareLaunchArgument
from launch.substitution import LaunchConfiguration
from launch.conditions import IfCondition, UnlessCondition

def generate_launch_description():

    example_node_executable_param = DeclareLaunchArgument(
        'example_node_executable_param', 
        default_value='false')

    #using prefix only when there is extarnal libraries from ros2 (keyboard)

    nodes = [

        #the if condition tells the programm that if It's true, launch that nodes
        Node(
            package="first_package",
            executable="example_node_executable_param",
            condition=IfCondition(LaunchConfiguration('example_node_executable_param'))
        ),
        Node(
            package="first_package",
            executable="example_node_executable",

            #if a node has modes as parameters, I can impost it in the launch file with 'parameters'
            parameters=[{'mode': 'go_around'}],
            
            prefix="xterm -e"
        )
    ]
    #the unless condition tells the programm if It's true, don't launch that node 
    return LaunchDescription([example_node_executable_param] + nodes)

# If I want to reverse the condition at the runtime, 
# typo: ros2 launch node_bringup nodes.launch.py example_node_executable_param:="true"