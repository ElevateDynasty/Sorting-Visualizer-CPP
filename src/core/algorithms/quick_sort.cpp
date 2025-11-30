#include "sorting.hpp"
#include <chrono>

namespace sorting {

// Simple quick sort without step tracking
void quickSort(std::vector<int>& arr, int low, int high) {
    if (low < high) {
        int pivot = arr[high];
        int i = low - 1;

        for (int j = low; j < high; j++) {
            if (arr[j] < pivot) {
                i++;
                std::swap(arr[i], arr[j]);
            }
        }
        std::swap(arr[i + 1], arr[high]);
        int partitionIndex = i + 1;

        quickSort(arr, low, partitionIndex - 1);
        quickSort(arr, partitionIndex + 1, high);
    }
}

// Helper class for quick sort with steps
class QuickSortHelper {
public:
    std::vector<SortStep> steps;
    SortStats stats;
    
    int partition(std::vector<int>& arr, int low, int high) {
        int pivot = arr[high];
        stats.array_accesses++;
        
        steps.push_back(SortStep(arr, high, -1, "pivot"));
        
        int i = low - 1;
        
        for (int j = low; j < high; j++) {
            stats.comparisons++;
            stats.array_accesses++;
            steps.push_back(SortStep(arr, j, high, "compare"));
            
            if (arr[j] < pivot) {
                i++;
                if (i != j) {
                    std::swap(arr[i], arr[j]);
                    stats.swaps++;
                    stats.array_accesses += 4;
                    steps.push_back(SortStep(arr, i, j, "swap"));
                }
            }
        }
        
        if (i + 1 != high) {
            std::swap(arr[i + 1], arr[high]);
            stats.swaps++;
            stats.array_accesses += 4;
            steps.push_back(SortStep(arr, i + 1, high, "swap"));
        }
        
        steps.push_back(SortStep(arr, i + 1, -1, "sorted"));
        
        return i + 1;
    }
    
    void quickSortRecursive(std::vector<int>& arr, int low, int high) {
        if (low < high) {
            int pi = partition(arr, low, high);
            quickSortRecursive(arr, low, pi - 1);
            quickSortRecursive(arr, pi + 1, high);
        }
    }
};

SortResult quickSortWithSteps(std::vector<int> arr) {
    SortResult result;
    result.stats.algorithm_name = "Quick Sort";
    result.stats.time_complexity_best = "O(n log n)";
    result.stats.time_complexity_avg = "O(n log n)";
    result.stats.time_complexity_worst = "O(n²)";
    result.stats.space_complexity = "O(log n)";
    result.stats.description = "Divide-and-conquer algorithm that picks a pivot and partitions the array.";
    
    auto start = std::chrono::high_resolution_clock::now();
    
    QuickSortHelper helper;
    helper.stats = result.stats;
    
    helper.steps.push_back(SortStep(arr, -1, -1, "initial"));
    
    if (!arr.empty()) {
        helper.quickSortRecursive(arr, 0, arr.size() - 1);
    }
    
    helper.steps.push_back(SortStep(arr, -1, -1, "complete"));
    
    auto end = std::chrono::high_resolution_clock::now();
    helper.stats.time_ms = std::chrono::duration<double, std::milli>(end - start).count();
    
    result.steps = helper.steps;
    result.stats = helper.stats;
    result.stats.algorithm_name = "Quick Sort";
    result.stats.time_complexity_best = "O(n log n)";
    result.stats.time_complexity_avg = "O(n log n)";
    result.stats.time_complexity_worst = "O(n²)";
    result.stats.space_complexity = "O(log n)";
    result.stats.description = "Divide-and-conquer algorithm that picks a pivot and partitions the array.";
    result.sorted_array = arr;
    
    return result;
}

} // namespace sorting