cmake_minimum_required(VERSION 3.14)
project(SortingVisualizer VERSION 1.0.0 LANGUAGES CXX)

# Set C++ standard
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

# Options
option(BUILD_PYTHON_BINDINGS "Build Python bindings using pybind11" ON)
option(BUILD_WASM "Build WebAssembly module" OFF)
option(BUILD_TESTS "Build unit tests" ON)

# Output directories
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/bin)
set(CMAKE_LIBRARY_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/lib)
set(CMAKE_ARCHIVE_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/lib)

# Add include directories
include_directories(${CMAKE_SOURCE_DIR}/src/core/algorithms)

# ============================================
# Core Library
# ============================================
add_library(sorting_core STATIC
    src/core/algorithms/bubble_sort.cpp
    src/core/algorithms/quick_sort.cpp
    src/core/algorithms/merge_sort.cpp
    src/core/algorithms/heap_sort.cpp
)

target_include_directories(sorting_core PUBLIC
    ${CMAKE_SOURCE_DIR}/src/core/algorithms
)

# ============================================
# Python Bindings (pybind11)
# ============================================
if(BUILD_PYTHON_BINDINGS)
    # Try to find pybind11
    find_package(pybind11 QUIET)
    
    if(pybind11_FOUND)
        message(STATUS "Found pybind11, building Python bindings")
        
        pybind11_add_module(sorting_cpp
            src/core/bindings/pybind_module.cpp
            src/core/algorithms/bubble_sort.cpp
            src/core/algorithms/quick_sort.cpp
            src/core/algorithms/merge_sort.cpp
            src/core/algorithms/heap_sort.cpp
        )
        
        target_include_directories(sorting_cpp PRIVATE
            ${CMAKE_SOURCE_DIR}/src/core/algorithms
        )
        
        # Install the Python module
        install(TARGETS sorting_cpp
            LIBRARY DESTINATION ${CMAKE_SOURCE_DIR}/src/visualization
        )
    else()
        message(WARNING "pybind11 not found. Python bindings will not be built.")
        message(STATUS "Install pybind11: pip install pybind11")
    endif()
endif()

# ============================================
# WebAssembly (Emscripten)
# ============================================
if(BUILD_WASM OR EMSCRIPTEN)
    message(STATUS "Building WebAssembly module")
    
    add_executable(sorting_wasm
        src/wasm/wasm_bindings.cpp
        src/core/algorithms/bubble_sort.cpp
        src/core/algorithms/quick_sort.cpp
        src/core/algorithms/merge_sort.cpp
        src/core/algorithms/heap_sort.cpp
    )
    
    target_include_directories(sorting_wasm PRIVATE
        ${CMAKE_SOURCE_DIR}/src/core/algorithms
    )
    
    # Emscripten settings
    if(EMSCRIPTEN)
        set_target_properties(sorting_wasm PROPERTIES
            SUFFIX ".js"
            LINK_FLAGS "-s WASM=1 -s MODULARIZE=1 -s EXPORT_NAME='SortingModule' --bind -s ALLOW_MEMORY_GROWTH=1 -O3"
        )
        
        # Copy output to web directory
        add_custom_command(TARGET sorting_wasm POST_BUILD
            COMMAND ${CMAKE_COMMAND} -E copy
                $<TARGET_FILE:sorting_wasm>
                ${CMAKE_SOURCE_DIR}/web/sorting_wasm.js
            COMMAND ${CMAKE_COMMAND} -E copy
                ${CMAKE_BINARY_DIR}/sorting_wasm.wasm
                ${CMAKE_SOURCE_DIR}/web/sorting_wasm.wasm
        )
    endif()
endif()

# ============================================
# Tests
# ============================================
if(BUILD_TESTS)
    # Try to find Google Test
    find_package(GTest QUIET)
    
    if(GTest_FOUND)
        message(STATUS "Found Google Test, building tests")
        enable_testing()
        
        add_executable(test_algorithms
            tests/test_algorithms.cpp
            src/core/algorithms/bubble_sort.cpp
            src/core/algorithms/quick_sort.cpp
            src/core/algorithms/merge_sort.cpp
            src/core/algorithms/heap_sort.cpp
        )
        
        target_include_directories(test_algorithms PRIVATE
            ${CMAKE_SOURCE_DIR}/src/core/algorithms
        )
        
        target_link_libraries(test_algorithms GTest::gtest GTest::gtest_main)
        
        add_test(NAME SortingTests COMMAND test_algorithms)
    else()
        message(STATUS "Google Test not found. Tests will not be built.")
        message(STATUS "Install Google Test: vcpkg install gtest (Windows) or apt install libgtest-dev (Linux)")
    endif()
endif()

# ============================================
# Installation
# ============================================
install(TARGETS sorting_core
    ARCHIVE DESTINATION lib
    LIBRARY DESTINATION lib
)

install(FILES src/core/algorithms/sorting.hpp
    DESTINATION include
)

# Print configuration summary
message(STATUS "")
message(STATUS "=== Sorting Visualizer Build Configuration ===")
message(STATUS "  C++ Standard:      ${CMAKE_CXX_STANDARD}")
message(STATUS "  Build Type:        ${CMAKE_BUILD_TYPE}")
message(STATUS "  Python Bindings:   ${BUILD_PYTHON_BINDINGS}")
message(STATUS "  WebAssembly:       ${BUILD_WASM}")
message(STATUS "  Tests:             ${BUILD_TESTS}")
message(STATUS "===============================================")
message(STATUS "")