from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, LogInfo, OpaqueFunction
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration, TextSubstitution
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory, get_package_prefix
import os

launch_args = [
    DeclareLaunchArgument(name='rviz_enable', default_value='false', description="enable rviz node"),
    DeclareLaunchArgument(name='config', default_value="euroc", description="euroc, tartanair"),
    DeclareLaunchArgument(name="config_path", default_value="", description="path to config file. If not empty, it will override the config argument")
]

def launch_setup(context):
    config_path = LaunchConfiguration('config_path').perform(context)
    if not os.path.isfile(config_path):
        return [
            LogInfo(
                msg="ERROR: config_path file: '{}' does not exist. - not starting ov2slam".format(config_path)
            )
        ]
        
    node1 = Node(
        package='ov2slam',
        executable='ov2slam_node',
        name='ov2slam_node',
        output='screen',
        arguments=[config_path]
    )
    
    node2 = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        condition=IfCondition(LaunchConfiguration('rviz_enable')),
        arguments=['-d', 
                   os.path.join(get_package_share_directory('ov2slam'), 'launch', 'ov2slam_visualization.rviz'),
                   "--ros-args", "--log-level", "warn"]
    )
    
    return [node1, node2]

def generate_launch_description():
    opfunc = OpaqueFunction(function=launch_setup)
    ld = LaunchDescription(launch_args)
    ld.add_action(opfunc)
    return ld