# Sorting Core Library CMakeLists.txt
cmake_minimum_required(VERSION 3.14)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Include directories
include_directories(algorithms)

# Source files for all sorting algorithms
set(ALGORITHM_SOURCES
    algorithms/bubble_sort.cpp
    algorithms/quick_sort.cpp
    algorithms/merge_sort.cpp
    algorithms/heap_sort.cpp
)

# Create static library
add_library(sorting_algorithms STATIC ${ALGORITHM_SOURCES})

target_include_directories(sorting_algorithms PUBLIC
    ${CMAKE_CURRENT_SOURCE_DIR}/algorithms
)

# If building as part of parent project with pybind11
if(TARGET pybind11::module)
    pybind11_add_module(sorting_cpp
        bindings/pybind_module.cpp
        ${ALGORITHM_SOURCES}
    )
    
    target_include_directories(sorting_cpp PRIVATE
        ${CMAKE_CURRENT_SOURCE_DIR}/algorithms
    )
endif()