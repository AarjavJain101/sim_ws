from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():

    # Declare launch argument
    num_laps_arg = DeclareLaunchArgument(
        "num_laps",
        default_value="3",
        description="Number of laps to complete before stopping",
    )

    num_laps = LaunchConfiguration("num_laps")

    # # Path to RealSense launch file
    # realsense_launch_dir = os.path.join(
    #     get_package_share_directory("realsense2_camera"), "launch"
    # )

    # # Include RealSense launch
    # realsense_camera = IncludeLaunchDescription(
    #     PythonLaunchDescriptionSource(
    #         os.path.join(realsense_launch_dir, "rs_launch.py")
    #     ),
    #     launch_arguments={
    #         "enable_depth": "true",
    #         "depth_module.profile": "1280x720x30",
    #         "pointcloud.enable": "false",
    #     }.items(),
    # )

    # Vision Safety Node with parameter
    safety_lidar = Node(
        package="milestone5",
        executable="safety_lidar",
        name="safety_lidar",
        output="screen",
        parameters=[{"num_laps": num_laps}],
    )

    # Vision Safety Node with parameter
    gap_follow_lidar = Node(
        package="milestone5",
        executable="gap_follow_lidar",
        name="gap_follow_lidar",
        output="screen",
        parameters=[{"num_laps": num_laps}],
    )

    ld = LaunchDescription()
    ld.add_action(num_laps_arg)
    # ld.add_action(realsense_camera)
    ld.add_action(safety_lidar)
    ld.add_action(gap_follow_lidar)

    return ld
