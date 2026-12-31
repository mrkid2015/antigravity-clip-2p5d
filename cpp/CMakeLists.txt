cmake_minimum_required(VERSION 3.20)
project(clip_engine CXX)
set(CMAKE_CXX_STANDARD 17)
add_executable(clip_engine
  src/main.cpp src/renderer.cpp src/skeleton.cpp src/physics.cpp src/timeline.cpp)
# Link your renderer backend here, e.g. raylib:
# find_package(raylib REQUIRED)
# target_link_libraries(clip_engine raylib)
