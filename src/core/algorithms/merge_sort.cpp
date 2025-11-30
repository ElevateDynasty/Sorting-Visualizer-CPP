#include "sorting.hpp"
#include <chrono>

namespace sorting {

// Simple merge function
void merge(std::vector<int>& arr, int left, int mid, int right) {
    int n1 = mid - left + 1;
    int n2 = right - mid;

    std::vector<int> L(n1);
    std::vector<int> R(n2);

    for (int i = 0; i < n1; i++)
        L[i] = arr[left + i];
    for (int j = 0; j < n2; j++)
        R[j] = arr[mid + 1 + j];

    int i = 0, j = 0;
    int k = left;

    while (i < n1 && j < n2) {
        if (L[i] <= R[j]) {
            arr[k] = L[i];
            i++;
        } else {
            arr[k] = R[j];
            j++;
        }
        k++;
    }

    while (i < n1) {
        arr[k] = L[i];
        i++;
        k++;
    }

    while (j < n2) {
        arr[k] = R[j];
        j++;
        k++;
    }
}

void mergeSort(std::vector<int>& arr, int left, int right) {
    if (left < right) {
        int mid = left + (right - left) / 2;

        mergeSort(arr, left, mid);
        mergeSort(arr, mid + 1, right);
        merge(arr, left, mid, right);
    }
}

// Helper class for merge sort with steps
class MergeSortHelper {
public:
    std::vector<SortStep> steps;
    SortStats stats;
    
    void mergeWithSteps(std::vector<int>& arr, int left, int mid, int right) {
        int n1 = mid - left + 1;
        int n2 = right - mid;
        
        std::vector<int> L(n1);
        std::vector<int> R(n2);
        
        for (int i = 0; i < n1; i++) {
            L[i] = arr[left + i];
            stats.array_accesses += 2;
        }
        for (int j = 0; j < n2; j++) {
            R[j] = arr[mid + 1 + j];
            stats.array_accesses += 2;
        }
        
        int i = 0, j = 0, k = left;
        
        while (i < n1 && j < n2) {
            stats.comparisons++;
            steps.push_back(SortStep(arr, left + i, mid + 1 + j, "compare"));
            
            if (L[i] <= R[j]) {
                arr[k] = L[i];
                i++;
            } else {
                arr[k] = R[j];
                j++;
            }
            stats.array_accesses++;
            steps.push_back(SortStep(arr, k, -1, "merge"));
            k++;
        }
        
        while (i < n1) {
            arr[k] = L[i];
            stats.array_accesses++;
            steps.push_back(SortStep(arr, k, -1, "merge"));
            i++;
            k++;
        }
        
        while (j < n2) {
            arr[k] = R[j];
            stats.array_accesses++;
            steps.push_back(SortStep(arr, k, -1, "merge"));
            j++;
            k++;
        }
    }
    
    void mergeSortRecursive(std::vector<int>& arr, int left, int right) {
        if (left < right) {
            int mid = left + (right - left) / 2;
            
            mergeSortRecursive(arr, left, mid);
            mergeSortRecursive(arr, mid + 1, right);
            mergeWithSteps(arr, left, mid, right);
        }
    }
};

SortResult mergeSortWithSteps(std::vector<int> arr) {
    SortResult result;
    result.stats.algorithm_name = "Merge Sort";
    result.stats.time_complexity_best = "O(n log n)";
    result.stats.time_complexity_avg = "O(n log n)";
    result.stats.time_complexity_worst = "O(n log n)";
    result.stats.space_complexity = "O(n)";
    result.stats.description = "Divide-and-conquer algorithm that divides array, sorts halves, and merges.";
    
    auto start = std::chrono::high_resolution_clock::now();
    
    MergeSortHelper helper;
    helper.stats = result.stats;
    
    helper.steps.push_back(SortStep(arr, -1, -1, "initial"));
    
    if (!arr.empty()) {
        helper.mergeSortRecursive(arr, 0, arr.size() - 1);
    }
    
    helper.steps.push_back(SortStep(arr, -1, -1, "complete"));
    
    auto end = std::chrono::high_resolution_clock::now();
    helper.stats.time_ms = std::chrono::duration<double, std::milli>(end - start).count();
    
    result.steps = helper.steps;
    result.stats = helper.stats;
    result.stats.algorithm_name = "Merge Sort";
    result.stats.time_complexity_best = "O(n log n)";
    result.stats.time_complexity_avg = "O(n log n)";
    result.stats.time_complexity_worst = "O(n log n)";
    result.stats.space_complexity = "O(n)";
    result.stats.description = "Divide-and-conquer algorithm that divides array, sorts halves, and merges.";
    result.sorted_array = arr;
    
    return result;
}

} // namespace sorting