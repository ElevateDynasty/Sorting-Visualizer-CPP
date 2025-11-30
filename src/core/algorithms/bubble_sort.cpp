#include "sorting.hpp"
#include <chrono>

namespace sorting {

// Simple bubble sort without step tracking
void bubbleSort(std::vector<int>& arr) {
    int n = arr.size();
    bool swapped;
    for (int i = 0; i < n - 1; i++) {
        swapped = false;
        for (int j = 0; j < n - i - 1; j++) {
            if (arr[j] > arr[j + 1]) {
                std::swap(arr[j], arr[j + 1]);
                swapped = true;
            }
        }
        if (!swapped) break;
    }
}

// Bubble sort with step tracking for visualization
SortResult bubbleSortWithSteps(std::vector<int> arr) {
    SortResult result;
    result.stats.algorithm_name = "Bubble Sort";
    result.stats.time_complexity_best = "O(n)";
    result.stats.time_complexity_avg = "O(n²)";
    result.stats.time_complexity_worst = "O(n²)";
    result.stats.space_complexity = "O(1)";
    result.stats.description = "Repeatedly swaps adjacent elements if they are in wrong order.";
    
    auto start = std::chrono::high_resolution_clock::now();
    
    int n = arr.size();
    bool swapped;
    
    // Initial state
    result.steps.push_back(SortStep(arr, -1, -1, "initial"));
    
    for (int i = 0; i < n - 1; i++) {
        swapped = false;
        for (int j = 0; j < n - i - 1; j++) {
            // Comparing
            result.stats.comparisons++;
            result.stats.array_accesses += 2;
            result.steps.push_back(SortStep(arr, j, j + 1, "compare"));
            
            if (arr[j] > arr[j + 1]) {
                std::swap(arr[j], arr[j + 1]);
                result.stats.swaps++;
                result.stats.array_accesses += 4;
                result.steps.push_back(SortStep(arr, j, j + 1, "swap"));
                swapped = true;
            }
        }
        // Mark last element as sorted
        result.steps.push_back(SortStep(arr, n - i - 1, -1, "sorted"));
        
        if (!swapped) break;
    }
    
    // Final sorted state
    result.steps.push_back(SortStep(arr, -1, -1, "complete"));
    
    auto end = std::chrono::high_resolution_clock::now();
    result.stats.time_ms = std::chrono::duration<double, std::milli>(end - start).count();
    result.sorted_array = arr;
    
    return result;
}

// Selection Sort
void selectionSort(std::vector<int>& arr) {
    int n = arr.size();
    for (int i = 0; i < n - 1; i++) {
        int min_idx = i;
        for (int j = i + 1; j < n; j++) {
            if (arr[j] < arr[min_idx]) {
                min_idx = j;
            }
        }
        if (min_idx != i) {
            std::swap(arr[i], arr[min_idx]);
        }
    }
}

SortResult selectionSortWithSteps(std::vector<int> arr) {
    SortResult result;
    result.stats.algorithm_name = "Selection Sort";
    result.stats.time_complexity_best = "O(n²)";
    result.stats.time_complexity_avg = "O(n²)";
    result.stats.time_complexity_worst = "O(n²)";
    result.stats.space_complexity = "O(1)";
    result.stats.description = "Finds the minimum element and places it at the beginning.";
    
    auto start = std::chrono::high_resolution_clock::now();
    
    int n = arr.size();
    result.steps.push_back(SortStep(arr, -1, -1, "initial"));
    
    for (int i = 0; i < n - 1; i++) {
        int min_idx = i;
        for (int j = i + 1; j < n; j++) {
            result.stats.comparisons++;
            result.stats.array_accesses += 2;
            result.steps.push_back(SortStep(arr, min_idx, j, "compare"));
            
            if (arr[j] < arr[min_idx]) {
                min_idx = j;
            }
        }
        if (min_idx != i) {
            std::swap(arr[i], arr[min_idx]);
            result.stats.swaps++;
            result.stats.array_accesses += 4;
            result.steps.push_back(SortStep(arr, i, min_idx, "swap"));
        }
        result.steps.push_back(SortStep(arr, i, -1, "sorted"));
    }
    
    result.steps.push_back(SortStep(arr, -1, -1, "complete"));
    
    auto end = std::chrono::high_resolution_clock::now();
    result.stats.time_ms = std::chrono::duration<double, std::milli>(end - start).count();
    result.sorted_array = arr;
    
    return result;
}

// Insertion Sort
void insertionSort(std::vector<int>& arr) {
    int n = arr.size();
    for (int i = 1; i < n; i++) {
        int key = arr[i];
        int j = i - 1;
        while (j >= 0 && arr[j] > key) {
            arr[j + 1] = arr[j];
            j--;
        }
        arr[j + 1] = key;
    }
}

SortResult insertionSortWithSteps(std::vector<int> arr) {
    SortResult result;
    result.stats.algorithm_name = "Insertion Sort";
    result.stats.time_complexity_best = "O(n)";
    result.stats.time_complexity_avg = "O(n²)";
    result.stats.time_complexity_worst = "O(n²)";
    result.stats.space_complexity = "O(1)";
    result.stats.description = "Builds sorted array one element at a time by inserting each element in its correct position.";
    
    auto start = std::chrono::high_resolution_clock::now();
    
    int n = arr.size();
    result.steps.push_back(SortStep(arr, -1, -1, "initial"));
    
    for (int i = 1; i < n; i++) {
        int key = arr[i];
        int j = i - 1;
        result.stats.array_accesses++;
        
        result.steps.push_back(SortStep(arr, i, -1, "pivot"));
        
        while (j >= 0 && arr[j] > key) {
            result.stats.comparisons++;
            result.stats.array_accesses += 2;
            result.steps.push_back(SortStep(arr, j, j + 1, "compare"));
            
            arr[j + 1] = arr[j];
            result.stats.array_accesses += 2;
            result.stats.swaps++;
            result.steps.push_back(SortStep(arr, j, j + 1, "swap"));
            j--;
        }
        if (j >= 0) {
            result.stats.comparisons++;
            result.stats.array_accesses++;
        }
        arr[j + 1] = key;
        result.stats.array_accesses++;
        result.steps.push_back(SortStep(arr, j + 1, -1, "sorted"));
    }
    
    result.steps.push_back(SortStep(arr, -1, -1, "complete"));
    
    auto end = std::chrono::high_resolution_clock::now();
    result.stats.time_ms = std::chrono::duration<double, std::milli>(end - start).count();
    result.sorted_array = arr;
    
    return result;
}

// Cocktail Shaker Sort (Bidirectional Bubble Sort)
SortResult cocktailSortWithSteps(std::vector<int> arr) {
    SortResult result;
    result.stats.algorithm_name = "Cocktail Shaker Sort";
    result.stats.time_complexity_best = "O(n)";
    result.stats.time_complexity_avg = "O(n²)";
    result.stats.time_complexity_worst = "O(n²)";
    result.stats.space_complexity = "O(1)";
    result.stats.description = "Bidirectional bubble sort that traverses in both directions.";
    
    auto start = std::chrono::high_resolution_clock::now();
    
    int n = arr.size();
    bool swapped = true;
    int start_idx = 0;
    int end_idx = n - 1;
    
    result.steps.push_back(SortStep(arr, -1, -1, "initial"));
    
    while (swapped) {
        swapped = false;
        
        // Forward pass
        for (int i = start_idx; i < end_idx; i++) {
            result.stats.comparisons++;
            result.stats.array_accesses += 2;
            result.steps.push_back(SortStep(arr, i, i + 1, "compare"));
            
            if (arr[i] > arr[i + 1]) {
                std::swap(arr[i], arr[i + 1]);
                result.stats.swaps++;
                result.stats.array_accesses += 4;
                result.steps.push_back(SortStep(arr, i, i + 1, "swap"));
                swapped = true;
            }
        }
        
        if (!swapped) break;
        
        result.steps.push_back(SortStep(arr, end_idx, -1, "sorted"));
        end_idx--;
        swapped = false;
        
        // Backward pass
        for (int i = end_idx - 1; i >= start_idx; i--) {
            result.stats.comparisons++;
            result.stats.array_accesses += 2;
            result.steps.push_back(SortStep(arr, i, i + 1, "compare"));
            
            if (arr[i] > arr[i + 1]) {
                std::swap(arr[i], arr[i + 1]);
                result.stats.swaps++;
                result.stats.array_accesses += 4;
                result.steps.push_back(SortStep(arr, i, i + 1, "swap"));
                swapped = true;
            }
        }
        
        result.steps.push_back(SortStep(arr, start_idx, -1, "sorted"));
        start_idx++;
    }
    
    result.steps.push_back(SortStep(arr, -1, -1, "complete"));
    
    auto end = std::chrono::high_resolution_clock::now();
    result.stats.time_ms = std::chrono::duration<double, std::milli>(end - start).count();
    result.sorted_array = arr;
    
    return result;
}

// Shell Sort
void shellSort(std::vector<int>& arr) {
    int n = arr.size();
    for (int gap = n / 2; gap > 0; gap /= 2) {
        for (int i = gap; i < n; i++) {
            int temp = arr[i];
            int j;
            for (j = i; j >= gap && arr[j - gap] > temp; j -= gap) {
                arr[j] = arr[j - gap];
            }
            arr[j] = temp;
        }
    }
}

SortResult shellSortWithSteps(std::vector<int> arr) {
    SortResult result;
    result.stats.algorithm_name = "Shell Sort";
    result.stats.time_complexity_best = "O(n log n)";
    result.stats.time_complexity_avg = "O(n^1.5)";
    result.stats.time_complexity_worst = "O(n²)";
    result.stats.space_complexity = "O(1)";
    result.stats.description = "Generalization of insertion sort using gap sequences.";
    
    auto start = std::chrono::high_resolution_clock::now();
    
    int n = arr.size();
    result.steps.push_back(SortStep(arr, -1, -1, "initial"));
    
    for (int gap = n / 2; gap > 0; gap /= 2) {
        for (int i = gap; i < n; i++) {
            int temp = arr[i];
            result.stats.array_accesses++;
            int j;
            
            for (j = i; j >= gap; j -= gap) {
                result.stats.comparisons++;
                result.stats.array_accesses++;
                result.steps.push_back(SortStep(arr, j, j - gap, "compare"));
                
                if (arr[j - gap] > temp) {
                    arr[j] = arr[j - gap];
                    result.stats.swaps++;
                    result.stats.array_accesses += 2;
                    result.steps.push_back(SortStep(arr, j, j - gap, "swap"));
                } else {
                    break;
                }
            }
            arr[j] = temp;
            result.stats.array_accesses++;
        }
    }
    
    result.steps.push_back(SortStep(arr, -1, -1, "complete"));
    
    auto end = std::chrono::high_resolution_clock::now();
    result.stats.time_ms = std::chrono::duration<double, std::milli>(end - start).count();
    result.sorted_array = arr;
    
    return result;
}

} // namespace sorting