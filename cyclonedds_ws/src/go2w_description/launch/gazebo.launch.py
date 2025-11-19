import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch_ros.actions import Node


def generate_launch_description():
    # 1) 启动 Gazebo：gzserver + gzclient
    gazebo_ros_share = get_package_share_directory('gazebo_ros')
    world = os.path.join(gazebo_ros_share, 'worlds', 'empty.world')

    # 直接调系统里的 gzserver，可执行文件在 PATH 中，而不是 gazebo_ros 包里
    gzserver = ExecuteProcess(
        cmd=[
            'gzserver',
            world,
            '-s', 'libgazebo_ros_init.so',
            '-s', 'libgazebo_ros_factory.so',
        ],
        output='screen'
    )



    # 2) Go2 URDF
    go2_share = get_package_share_directory('go2w_description')
    urdf_file = os.path.join(go2_share, 'urdf', 'go2w_description.urdf')

    with open(urdf_file, 'r') as f:
        robot_description = f.read()

    # 给 TF / RViz 用的 robot_state_publisher
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': robot_description}],
    )

    # base -> base_footprint 的静态 TF
    static_tf = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        name='tf_base_to_footprint',
        arguments=[
            '0', '0', '0',
            '0', '0', '0',
            'base', 'base_footprint',
        ],
        output='screen',
    )

    # 3) 把 URDF 中的机器人生成到 Gazebo 里
    spawn_entity = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=[
            '-file', urdf_file,
            '-entity', 'go2w',
        ],
        output='screen',
    )

    return LaunchDescription([
        gzserver,
        # gzclient,
        robot_state_publisher,
        static_tf,
        spawn_entity,
    ])
