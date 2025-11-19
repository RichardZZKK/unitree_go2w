cmake_minimum_required(VERSION 3.5)
project(go2w_description)

# 这个包只是安装模型/urdf/launch，不需要额外依赖
find_package(ament_cmake REQUIRED)

# 如果你用到了 xacro，可以加上（有就写，没有可以先不写）
# find_package(xacro REQUIRED)

install(
  DIRECTORY
    launch
	config
    urdf
    meshes
	dae
  DESTINATION
    share/${PROJECT_NAME}
)

ament_package()
