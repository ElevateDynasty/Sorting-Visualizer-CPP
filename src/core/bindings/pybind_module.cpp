#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include <vector>
#include "../algorithms/sorting.hpp"

namespace py = pybind11;

PYBIND11_MODULE(sorting_cpp, m) {
    m.doc() = "Sorting algorithms implemented in C++ with visualization support";

    // Bind SortStep structure
    py::class_<sorting::SortStep>(m, "SortStep")
        .def(py::init<>())
        .def_readwrite("array_state", &sorting::SortStep::array_state)
        .def_readwrite("index1", &sorting::SortStep::index1)
        .def_readwrite("index2", &sorting::SortStep::index2)
        .def_readwrite("action", &sorting::SortStep::action);

    // Bind SortStats structure
    py::class_<sorting::SortStats>(m, "SortStats")
        .def(py::init<>())
        .def_readwrite("comparisons", &sorting::SortStats::comparisons)
        .def_readwrite("swaps", &sorting::SortStats::swaps)
        .def_readwrite("array_accesses", &sorting::SortStats::array_accesses)
        .def_readwrite("time_ms", &sorting::SortStats::time_ms)
        .def_readwrite("algorithm_name", &sorting::SortStats::algorithm_name)
        .def_readwrite("time_complexity_best", &sorting::SortStats::time_complexity_best)
        .def_readwrite("time_complexity_avg", &sorting::SortStats::time_complexity_avg)
        .def_readwrite("time_complexity_worst", &sorting::SortStats::time_complexity_worst)
        .def_readwrite("space_complexity", &sorting::SortStats::space_complexity)
        .def_readwrite("description", &sorting::SortStats::description);

    // Bind SortResult structure
    py::class_<sorting::SortResult>(m, "SortResult")
        .def(py::init<>())
        .def_readwrite("sorted_array", &sorting::SortResult::sorted_array)
        .def_readwrite("steps", &sorting::SortResult::steps)
        .def_readwrite("stats", &sorting::SortResult::stats);

    // Sorting functions with step tracking
    m.def("bubble_sort", &sorting::bubbleSortWithSteps, 
          "Bubble sort with visualization steps",
          py::arg("arr"));
    
    m.def("selection_sort", &sorting::selectionSortWithSteps,
          "Selection sort with visualization steps",
          py::arg("arr"));
    
    m.def("insertion_sort", &sorting::insertionSortWithSteps,
          "Insertion sort with visualization steps",
          py::arg("arr"));
    
    m.def("quick_sort", &sorting::quickSortWithSteps,
          "Quick sort with visualization steps",
          py::arg("arr"));
    
    m.def("merge_sort", &sorting::mergeSortWithSteps,
          "Merge sort with visualization steps",
          py::arg("arr"));
    
    m.def("heap_sort", &sorting::heapSortWithSteps,
          "Heap sort with visualization steps",
          py::arg("arr"));
    
    m.def("radix_sort", &sorting::radixSortWithSteps,
          "Radix sort with visualization steps",
          py::arg("arr"));
    
    m.def("shell_sort", &sorting::shellSortWithSteps,
          "Shell sort with visualization steps",
          py::arg("arr"));
    
    m.def("counting_sort", &sorting::countingSortWithSteps,
          "Counting sort with visualization steps",
          py::arg("arr"));
    
    m.def("cocktail_sort", &sorting::cocktailSortWithSteps,
          "Cocktail shaker sort with visualization steps",
          py::arg("arr"));

    // Run sort by algorithm name
    m.def("run_sort", &sorting::runSort,
          "Run a sorting algorithm by name",
          py::arg("algorithm_name"), py::arg("arr"));

    // Utility functions
    m.def("generate_random_array", &sorting::generateRandomArray,
          "Generate a random array",
          py::arg("size"), py::arg("min_val") = 1, py::arg("max_val") = 100);
    
    m.def("generate_nearly_sorted_array", &sorting::generateNearlySortedArray,
          "Generate a nearly sorted array",
          py::arg("size"), py::arg("swaps") = 5);
    
    m.def("generate_reversed_array", &sorting::generateReversedArray,
          "Generate a reversed array",
          py::arg("size"));
    
    m.def("generate_sorted_array", &sorting::generateSortedArray,
          "Generate a sorted array",
          py::arg("size"));

    m.def("get_algorithm_names", &sorting::getAlgorithmNames,
          "Get list of available algorithm names");
    
    m.def("get_algorithm_info", &sorting::getAlgorithmInfo,
          "Get algorithm information by name",
          py::arg("name"));
}