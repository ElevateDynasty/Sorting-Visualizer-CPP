#ifndef SORTING_HPP
#define SORTING_HPP

#include <vector>
#include <string>
#include <chrono>
#include <functional>
#include <algorithm>
#include <random>

namespace sorting {

// ============================================================================
// DATA STRUCTURES FOR VISUALIZATION
// ============================================================================

// Structure to hold a single step of the sorting process for visualization
struct SortStep {
    std::vector<int> array_state;
    int index1;           // First index being compared/swapped
    int index2;           // Second index being compared/swapped
    std::string action;   // "compare", "swap", "sorted", "pivot", "merge"
    
    SortStep() : index1(-1), index2(-1), action("") {}
    
    SortStep(const std::vector<int>& arr, int i1 = -1, int i2 = -1, 
             const std::string& act = "")
        : array_state(arr), index1(i1), index2(i2), action(act) {}
};

// Structure to hold sorting statistics and complexity info
struct SortStats {
    int comparisons = 0;
    int swaps = 0;
    int array_accesses = 0;
    double time_ms = 0.0;
    std::string algorithm_name;
    std::string time_complexity_best;
    std::string time_complexity_avg;
    std::string time_complexity_worst;
    std::string space_complexity;
    std::string description;
};

// ============================================================================
// SORTING RESULT STRUCTURE
// ============================================================================

struct SortResult {
    std::vector<int> sorted_array;
    std::vector<SortStep> steps;
    SortStats stats;
};

// ============================================================================
// SORTING ALGORITHMS WITH STEP TRACKING
// ============================================================================

// Bubble Sort - O(n²) average, O(1) space
SortResult bubbleSortWithSteps(std::vector<int> arr);

// Selection Sort - O(n²) average, O(1) space
SortResult selectionSortWithSteps(std::vector<int> arr);

// Insertion Sort - O(n²) average, O(1) space
SortResult insertionSortWithSteps(std::vector<int> arr);

// Quick Sort - O(n log n) average, O(log n) space
SortResult quickSortWithSteps(std::vector<int> arr);

// Merge Sort - O(n log n) average, O(n) space
SortResult mergeSortWithSteps(std::vector<int> arr);

// Heap Sort - O(n log n) average, O(1) space
SortResult heapSortWithSteps(std::vector<int> arr);

// Radix Sort - O(nk) average, O(n+k) space
SortResult radixSortWithSteps(std::vector<int> arr);

// Shell Sort - O(n log n) to O(n²), O(1) space
SortResult shellSortWithSteps(std::vector<int> arr);

// Counting Sort - O(n+k), O(k) space
SortResult countingSortWithSteps(std::vector<int> arr);

// Cocktail Shaker Sort - O(n²), O(1) space
SortResult cocktailSortWithSteps(std::vector<int> arr);

// ============================================================================
// SIMPLE SORTING FUNCTIONS (without step tracking)
// ============================================================================

void bubbleSort(std::vector<int>& arr);
void selectionSort(std::vector<int>& arr);
void insertionSort(std::vector<int>& arr);
void quickSort(std::vector<int>& arr, int low, int high);
void mergeSort(std::vector<int>& arr, int left, int right);
void heapSort(std::vector<int>& arr);
void radixSort(std::vector<int>& arr);
void shellSort(std::vector<int>& arr);

// ============================================================================
// UTILITY FUNCTIONS
// ============================================================================

// Generate random array
std::vector<int> generateRandomArray(int size, int minVal = 1, int maxVal = 100);

// Generate nearly sorted array
std::vector<int> generateNearlySortedArray(int size, int swaps = 5);

// Generate reversed array
std::vector<int> generateReversedArray(int size);

// Generate sorted array
std::vector<int> generateSortedArray(int size);

// Get list of available algorithm names
std::vector<std::string> getAlgorithmNames();

// Get algorithm info by name
SortStats getAlgorithmInfo(const std::string& name);

// Run sorting by algorithm name
SortResult runSort(const std::string& algorithmName, std::vector<int> arr);

} // namespace sorting

#endif // SORTING_HPP