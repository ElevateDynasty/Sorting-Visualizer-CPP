#include <emscripten/bind.h>
#include <emscripten/val.h>
#include <vector>
#include <string>
#include "../core/algorithms/sorting.hpp"

using namespace emscripten;

// Wrapper functions to convert C++ types to JavaScript-friendly types

val getSortStepAsObject(const sorting::SortStep& step) {
    val obj = val::object();
    obj.set("array_state", val::array(step.array_state));
    obj.set("index1", step.index1);
    obj.set("index2", step.index2);
    obj.set("action", step.action);
    return obj;
}

val getSortStatsAsObject(const sorting::SortStats& stats) {
    val obj = val::object();
    obj.set("comparisons", stats.comparisons);
    obj.set("swaps", stats.swaps);
    obj.set("array_accesses", stats.array_accesses);
    obj.set("time_ms", stats.time_ms);
    obj.set("algorithm_name", stats.algorithm_name);
    obj.set("time_complexity_best", stats.time_complexity_best);
    obj.set("time_complexity_avg", stats.time_complexity_avg);
    obj.set("time_complexity_worst", stats.time_complexity_worst);
    obj.set("space_complexity", stats.space_complexity);
    obj.set("description", stats.description);
    return obj;
}

val getSortResultAsObject(const sorting::SortResult& result) {
    val obj = val::object();
    obj.set("sorted_array", val::array(result.sorted_array));
    
    val stepsArray = val::array();
    for (size_t i = 0; i < result.steps.size(); i++) {
        stepsArray.call<void>("push", getSortStepAsObject(result.steps[i]));
    }
    obj.set("steps", stepsArray);
    obj.set("stats", getSortStatsAsObject(result.stats));
    
    return obj;
}

// Wrapper functions for each sorting algorithm
val bubbleSortJS(val jsArray) {
    std::vector<int> arr;
    int length = jsArray["length"].as<int>();
    for (int i = 0; i < length; i++) {
        arr.push_back(jsArray[i].as<int>());
    }
    return getSortResultAsObject(sorting::bubbleSortWithSteps(arr));
}

val selectionSortJS(val jsArray) {
    std::vector<int> arr;
    int length = jsArray["length"].as<int>();
    for (int i = 0; i < length; i++) {
        arr.push_back(jsArray[i].as<int>());
    }
    return getSortResultAsObject(sorting::selectionSortWithSteps(arr));
}

val insertionSortJS(val jsArray) {
    std::vector<int> arr;
    int length = jsArray["length"].as<int>();
    for (int i = 0; i < length; i++) {
        arr.push_back(jsArray[i].as<int>());
    }
    return getSortResultAsObject(sorting::insertionSortWithSteps(arr));
}

val quickSortJS(val jsArray) {
    std::vector<int> arr;
    int length = jsArray["length"].as<int>();
    for (int i = 0; i < length; i++) {
        arr.push_back(jsArray[i].as<int>());
    }
    return getSortResultAsObject(sorting::quickSortWithSteps(arr));
}

val mergeSortJS(val jsArray) {
    std::vector<int> arr;
    int length = jsArray["length"].as<int>();
    for (int i = 0; i < length; i++) {
        arr.push_back(jsArray[i].as<int>());
    }
    return getSortResultAsObject(sorting::mergeSortWithSteps(arr));
}

val heapSortJS(val jsArray) {
    std::vector<int> arr;
    int length = jsArray["length"].as<int>();
    for (int i = 0; i < length; i++) {
        arr.push_back(jsArray[i].as<int>());
    }
    return getSortResultAsObject(sorting::heapSortWithSteps(arr));
}

val radixSortJS(val jsArray) {
    std::vector<int> arr;
    int length = jsArray["length"].as<int>();
    for (int i = 0; i < length; i++) {
        arr.push_back(jsArray[i].as<int>());
    }
    return getSortResultAsObject(sorting::radixSortWithSteps(arr));
}

val shellSortJS(val jsArray) {
    std::vector<int> arr;
    int length = jsArray["length"].as<int>();
    for (int i = 0; i < length; i++) {
        arr.push_back(jsArray[i].as<int>());
    }
    return getSortResultAsObject(sorting::shellSortWithSteps(arr));
}

val countingSortJS(val jsArray) {
    std::vector<int> arr;
    int length = jsArray["length"].as<int>();
    for (int i = 0; i < length; i++) {
        arr.push_back(jsArray[i].as<int>());
    }
    return getSortResultAsObject(sorting::countingSortWithSteps(arr));
}

val cocktailSortJS(val jsArray) {
    std::vector<int> arr;
    int length = jsArray["length"].as<int>();
    for (int i = 0; i < length; i++) {
        arr.push_back(jsArray[i].as<int>());
    }
    return getSortResultAsObject(sorting::cocktailSortWithSteps(arr));
}

val runSortJS(std::string algorithmName, val jsArray) {
    std::vector<int> arr;
    int length = jsArray["length"].as<int>();
    for (int i = 0; i < length; i++) {
        arr.push_back(jsArray[i].as<int>());
    }
    return getSortResultAsObject(sorting::runSort(algorithmName, arr));
}

val generateRandomArrayJS(int size, int minVal, int maxVal) {
    std::vector<int> arr = sorting::generateRandomArray(size, minVal, maxVal);
    return val::array(arr);
}

val generateNearlySortedArrayJS(int size, int swaps) {
    std::vector<int> arr = sorting::generateNearlySortedArray(size, swaps);
    return val::array(arr);
}

val generateReversedArrayJS(int size) {
    std::vector<int> arr = sorting::generateReversedArray(size);
    return val::array(arr);
}

val generateSortedArrayJS(int size) {
    std::vector<int> arr = sorting::generateSortedArray(size);
    return val::array(arr);
}

val getAlgorithmNamesJS() {
    std::vector<std::string> names = sorting::getAlgorithmNames();
    val arr = val::array();
    for (const auto& name : names) {
        arr.call<void>("push", name);
    }
    return arr;
}

val getAlgorithmInfoJS(std::string name) {
    return getSortStatsAsObject(sorting::getAlgorithmInfo(name));
}

EMSCRIPTEN_BINDINGS(sorting_wasm) {
    // Sorting functions
    function("bubbleSort", &bubbleSortJS);
    function("selectionSort", &selectionSortJS);
    function("insertionSort", &insertionSortJS);
    function("quickSort", &quickSortJS);
    function("mergeSort", &mergeSortJS);
    function("heapSort", &heapSortJS);
    function("radixSort", &radixSortJS);
    function("shellSort", &shellSortJS);
    function("countingSort", &countingSortJS);
    function("cocktailSort", &cocktailSortJS);
    
    // Generic sort by name
    function("runSort", &runSortJS);
    
    // Utility functions
    function("generateRandomArray", &generateRandomArrayJS);
    function("generateNearlySortedArray", &generateNearlySortedArrayJS);
    function("generateReversedArray", &generateReversedArrayJS);
    function("generateSortedArray", &generateSortedArrayJS);
    function("getAlgorithmNames", &getAlgorithmNamesJS);
    function("getAlgorithmInfo", &getAlgorithmInfoJS);
}