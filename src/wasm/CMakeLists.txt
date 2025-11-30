# WebAssembly CMakeLists.txt
cmake_minimum_required(VERSION 3.14)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Source files
set(WASM_SOURCES
    wasm_bindings.cpp
    ../core/algorithms/bubble_sort.cpp
    ../core/algorithms/quick_sort.cpp
    ../core/algorithms/merge_sort.cpp
    ../core/algorithms/heap_sort.cpp
)

# Include directories
include_directories(${CMAKE_CURRENT_SOURCE_DIR}/../core/algorithms)

if(EMSCRIPTEN)
    # Create the WebAssembly module
    add_executable(sorting_wasm ${WASM_SOURCES})
    
    target_include_directories(sorting_wasm PRIVATE
        ${CMAKE_CURRENT_SOURCE_DIR}/../core/algorithms
    )
    
    # Emscripten compile flags
    set_target_properties(sorting_wasm PROPERTIES
        SUFFIX ".js"
        LINK_FLAGS "-s WASM=1 \
                    -s MODULARIZE=1 \
                    -s EXPORT_NAME='SortingModule' \
                    --bind \
                    -s ALLOW_MEMORY_GROWTH=1 \
                    -s NO_EXIT_RUNTIME=1 \
                    -s ENVIRONMENT='web' \
                    -O3"
    )
    
    # Copy to web directory after build
    add_custom_command(TARGET sorting_wasm POST_BUILD
        COMMAND ${CMAKE_COMMAND} -E make_directory ${CMAKE_SOURCE_DIR}/web
        COMMAND ${CMAKE_COMMAND} -E copy
            $<TARGET_FILE:sorting_wasm>
            ${CMAKE_SOURCE_DIR}/web/sorting_wasm.js
        COMMAND ${CMAKE_COMMAND} -E copy
            ${CMAKE_BINARY_DIR}/src/wasm/sorting_wasm.wasm
            ${CMAKE_SOURCE_DIR}/web/sorting_wasm.wasm
        COMMENT "Copying WebAssembly files to web directory"
    )
else()
    message(STATUS "Emscripten not detected. WASM module will not be built.")
    message(STATUS "To build WASM, use: emcmake cmake .. && make")
endif()