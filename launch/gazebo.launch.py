from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    # Create a list to hold all nodes
    nodes = []
  
    # Add your first node
    nodes.append(Node(
        package='my_package',
        executable='my_node_executable',
        name='my_node',
        output='screen'
    ))
  
    # Add another node
    nodes.append(Node(
        package='my_package',
        executable='another_node',
        name='another_node',
        output='screen'
    ))
  
    # Return the launch description
    return LaunchDescription(nodes)