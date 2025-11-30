#include "sorting.hpp"
#include <chrono>

namespace sorting {

// Simple heapify
void heapify(std::vector<int>& arr, int n, int i) {
    int largest = i; 
    int left = 2 * i + 1; 
    int right = 2 * i + 2; 

    if (left < n && arr[left] > arr[largest])
        largest = left;

    if (right < n && arr[right] > arr[largest])
        largest = right;

    if (largest != i) {
        std::swap(arr[i], arr[largest]);
        heapify(arr, n, largest);
    }
}

void heapSort(std::vector<int>& arr) {
    int n = arr.size();

    for (int i = n / 2 - 1; i >= 0; i--)
        heapify(arr, n, i);

    for (int i = n - 1; i >= 0; i--) {
        std::swap(arr[0], arr[i]);
        heapify(arr, i, 0);
    }
}

// Helper class for heap sort with steps
class HeapSortHelper {
public:
    std::vector<SortStep> steps;
    SortStats stats;
    
    void heapifyWithSteps(std::vector<int>& arr, int n, int i) {
        int largest = i;
        int left = 2 * i + 1;
        int right = 2 * i + 2;
        
        if (left < n) {
            stats.comparisons++;
            stats.array_accesses += 2;
            steps.push_back(SortStep(arr, left, largest, "compare"));
            if (arr[left] > arr[largest]) {
                largest = left;
            }
        }
        
        if (right < n) {
            stats.comparisons++;
            stats.array_accesses += 2;
            steps.push_back(SortStep(arr, right, largest, "compare"));
            if (arr[right] > arr[largest]) {
                largest = right;
            }
        }
        
        if (largest != i) {
            std::swap(arr[i], arr[largest]);
            stats.swaps++;
            stats.array_accesses += 4;
            steps.push_back(SortStep(arr, i, largest, "swap"));
            heapifyWithSteps(arr, n, largest);
        }
    }
};

SortResult heapSortWithSteps(std::vector<int> arr) {
    SortResult result;
    result.stats.algorithm_name = "Heap Sort";
    result.stats.time_complexity_best = "O(n log n)";
    result.stats.time_complexity_avg = "O(n log n)";
    result.stats.time_complexity_worst = "O(n log n)";
    result.stats.space_complexity = "O(1)";
    result.stats.description = "Uses a binary heap data structure to sort elements.";
    
    auto start = std::chrono::high_resolution_clock::now();
    
    HeapSortHelper helper;
    helper.stats = result.stats;
    
    int n = arr.size();
    
    helper.steps.push_back(SortStep(arr, -1, -1, "initial"));
    
    // Build max heap
    for (int i = n / 2 - 1; i >= 0; i--) {
        helper.heapifyWithSteps(arr, n, i);
    }
    
    // Extract elements from heap
    for (int i = n - 1; i > 0; i--) {
        std::swap(arr[0], arr[i]);
        helper.stats.swaps++;
        helper.stats.array_accesses += 4;
        helper.steps.push_back(SortStep(arr, 0, i, "swap"));
        helper.steps.push_back(SortStep(arr, i, -1, "sorted"));
        
        helper.heapifyWithSteps(arr, i, 0);
    }
    
    helper.steps.push_back(SortStep(arr, -1, -1, "complete"));
    
    auto end = std::chrono::high_resolution_clock::now();
    helper.stats.time_ms = std::chrono::duration<double, std::milli>(end - start).count();
    
    result.steps = helper.steps;
    result.stats = helper.stats;
    result.stats.algorithm_name = "Heap Sort";
    result.stats.time_complexity_best = "O(n log n)";
    result.stats.time_complexity_avg = "O(n log n)";
    result.stats.time_complexity_worst = "O(n log n)";
    result.stats.space_complexity = "O(1)";
    result.stats.description = "Uses a binary heap data structure to sort elements.";
    result.sorted_array = arr;
    
    return result;
}

// Radix Sort
void radixSort(std::vector<int>& arr) {
    if (arr.empty()) return;
    
    int maxVal = *std::max_element(arr.begin(), arr.end());
    
    for (int exp = 1; maxVal / exp > 0; exp *= 10) {
        std::vector<int> output(arr.size());
        std::vector<int> count(10, 0);
        
        for (int i = 0; i < (int)arr.size(); i++) {
            count[(arr[i] / exp) % 10]++;
        }
        
        for (int i = 1; i < 10; i++) {
            count[i] += count[i - 1];
        }
        
        for (int i = arr.size() - 1; i >= 0; i--) {
            output[count[(arr[i] / exp) % 10] - 1] = arr[i];
            count[(arr[i] / exp) % 10]--;
        }
        
        arr = output;
    }
}

SortResult radixSortWithSteps(std::vector<int> arr) {
    SortResult result;
    result.stats.algorithm_name = "Radix Sort";
    result.stats.time_complexity_best = "O(nk)";
    result.stats.time_complexity_avg = "O(nk)";
    result.stats.time_complexity_worst = "O(nk)";
    result.stats.space_complexity = "O(n + k)";
    result.stats.description = "Non-comparative sort that groups elements by individual digits.";
    
    auto start = std::chrono::high_resolution_clock::now();
    
    if (arr.empty()) {
        result.sorted_array = arr;
        return result;
    }
    
    result.steps.push_back(SortStep(arr, -1, -1, "initial"));
    
    int maxVal = *std::max_element(arr.begin(), arr.end());
    result.stats.array_accesses += arr.size();
    
    for (int exp = 1; maxVal / exp > 0; exp *= 10) {
        std::vector<int> output(arr.size());
        std::vector<int> count(10, 0);
        
        // Count occurrences
        for (int i = 0; i < (int)arr.size(); i++) {
            count[(arr[i] / exp) % 10]++;
            result.stats.array_accesses++;
            result.steps.push_back(SortStep(arr, i, -1, "compare"));
        }
        
        // Build cumulative count
        for (int i = 1; i < 10; i++) {
            count[i] += count[i - 1];
        }
        
        // Build output array
        for (int i = arr.size() - 1; i >= 0; i--) {
            int digit = (arr[i] / exp) % 10;
            output[count[digit] - 1] = arr[i];
            count[digit]--;
            result.stats.array_accesses += 2;
        }
        
        arr = output;
        result.stats.swaps += arr.size();
        result.steps.push_back(SortStep(arr, -1, -1, "merge"));
    }
    
    result.steps.push_back(SortStep(arr, -1, -1, "complete"));
    
    auto end = std::chrono::high_resolution_clock::now();
    result.stats.time_ms = std::chrono::duration<double, std::milli>(end - start).count();
    result.sorted_array = arr;
    
    return result;
}

// Counting Sort
SortResult countingSortWithSteps(std::vector<int> arr) {
    SortResult result;
    result.stats.algorithm_name = "Counting Sort";
    result.stats.time_complexity_best = "O(n + k)";
    result.stats.time_complexity_avg = "O(n + k)";
    result.stats.time_complexity_worst = "O(n + k)";
    result.stats.space_complexity = "O(k)";
    result.stats.description = "Non-comparative sort that counts occurrences of each element.";
    
    auto start = std::chrono::high_resolution_clock::now();
    
    if (arr.empty()) {
        result.sorted_array = arr;
        return result;
    }
    
    result.steps.push_back(SortStep(arr, -1, -1, "initial"));
    
    int maxVal = *std::max_element(arr.begin(), arr.end());
    int minVal = *std::min_element(arr.begin(), arr.end());
    result.stats.array_accesses += 2 * arr.size();
    
    int range = maxVal - minVal + 1;
    std::vector<int> count(range, 0);
    std::vector<int> output(arr.size());
    
    // Count occurrences
    for (int i = 0; i < (int)arr.size(); i++) {
        count[arr[i] - minVal]++;
        result.stats.array_accesses++;
        result.steps.push_back(SortStep(arr, i, -1, "compare"));
    }
    
    // Build cumulative count
    for (int i = 1; i < range; i++) {
        count[i] += count[i - 1];
    }
    
    // Build output
    for (int i = arr.size() - 1; i >= 0; i--) {
        output[count[arr[i] - minVal] - 1] = arr[i];
        count[arr[i] - minVal]--;
        result.stats.array_accesses += 2;
    }
    
    arr = output;
    result.stats.swaps = arr.size();
    result.steps.push_back(SortStep(arr, -1, -1, "complete"));
    
    auto end = std::chrono::high_resolution_clock::now();
    result.stats.time_ms = std::chrono::duration<double, std::milli>(end - start).count();
    result.sorted_array = arr;
    
    return result;
}

// Utility functions
std::vector<int> generateRandomArray(int size, int minVal, int maxVal) {
    std::vector<int> arr(size);
    std::random_device rd;
    std::mt19937 gen(rd());
    std::uniform_int_distribution<> dis(minVal, maxVal);
    
    for (int i = 0; i < size; i++) {
        arr[i] = dis(gen);
    }
    return arr;
}

std::vector<int> generateNearlySortedArray(int size, int swaps) {
    std::vector<int> arr(size);
    for (int i = 0; i < size; i++) {
        arr[i] = i + 1;
    }
    
    std::random_device rd;
    std::mt19937 gen(rd());
    std::uniform_int_distribution<> dis(0, size - 1);
    
    for (int i = 0; i < swaps; i++) {
        int idx1 = dis(gen);
        int idx2 = dis(gen);
        std::swap(arr[idx1], arr[idx2]);
    }
    return arr;
}

std::vector<int> generateReversedArray(int size) {
    std::vector<int> arr(size);
    for (int i = 0; i < size; i++) {
        arr[i] = size - i;
    }
    return arr;
}

std::vector<int> generateSortedArray(int size) {
    std::vector<int> arr(size);
    for (int i = 0; i < size; i++) {
        arr[i] = i + 1;
    }
    return arr;
}

std::vector<std::string> getAlgorithmNames() {
    return {
        "Bubble Sort",
        "Selection Sort",
        "Insertion Sort",
        "Quick Sort",
        "Merge Sort",
        "Heap Sort",
        "Radix Sort",
        "Shell Sort",
        "Counting Sort",
        "Cocktail Shaker Sort"
    };
}

SortStats getAlgorithmInfo(const std::string& name) {
    SortStats stats;
    stats.algorithm_name = name;
    
    if (name == "Bubble Sort") {
        stats.time_complexity_best = "O(n)";
        stats.time_complexity_avg = "O(n²)";
        stats.time_complexity_worst = "O(n²)";
        stats.space_complexity = "O(1)";
        stats.description = "Repeatedly swaps adjacent elements if they are in wrong order.";
    } else if (name == "Selection Sort") {
        stats.time_complexity_best = "O(n²)";
        stats.time_complexity_avg = "O(n²)";
        stats.time_complexity_worst = "O(n²)";
        stats.space_complexity = "O(1)";
        stats.description = "Finds the minimum element and places it at the beginning.";
    } else if (name == "Insertion Sort") {
        stats.time_complexity_best = "O(n)";
        stats.time_complexity_avg = "O(n²)";
        stats.time_complexity_worst = "O(n²)";
        stats.space_complexity = "O(1)";
        stats.description = "Builds sorted array one element at a time.";
    } else if (name == "Quick Sort") {
        stats.time_complexity_best = "O(n log n)";
        stats.time_complexity_avg = "O(n log n)";
        stats.time_complexity_worst = "O(n²)";
        stats.space_complexity = "O(log n)";
        stats.description = "Divide-and-conquer using pivot partitioning.";
    } else if (name == "Merge Sort") {
        stats.time_complexity_best = "O(n log n)";
        stats.time_complexity_avg = "O(n log n)";
        stats.time_complexity_worst = "O(n log n)";
        stats.space_complexity = "O(n)";
        stats.description = "Divide-and-conquer that divides, sorts, and merges.";
    } else if (name == "Heap Sort") {
        stats.time_complexity_best = "O(n log n)";
        stats.time_complexity_avg = "O(n log n)";
        stats.time_complexity_worst = "O(n log n)";
        stats.space_complexity = "O(1)";
        stats.description = "Uses binary heap data structure.";
    } else if (name == "Radix Sort") {
        stats.time_complexity_best = "O(nk)";
        stats.time_complexity_avg = "O(nk)";
        stats.time_complexity_worst = "O(nk)";
        stats.space_complexity = "O(n + k)";
        stats.description = "Non-comparative sort using digit grouping.";
    } else if (name == "Shell Sort") {
        stats.time_complexity_best = "O(n log n)";
        stats.time_complexity_avg = "O(n^1.5)";
        stats.time_complexity_worst = "O(n²)";
        stats.space_complexity = "O(1)";
        stats.description = "Generalization of insertion sort with gap sequences.";
    } else if (name == "Counting Sort") {
        stats.time_complexity_best = "O(n + k)";
        stats.time_complexity_avg = "O(n + k)";
        stats.time_complexity_worst = "O(n + k)";
        stats.space_complexity = "O(k)";
        stats.description = "Non-comparative sort counting element occurrences.";
    } else if (name == "Cocktail Shaker Sort") {
        stats.time_complexity_best = "O(n)";
        stats.time_complexity_avg = "O(n²)";
        stats.time_complexity_worst = "O(n²)";
        stats.space_complexity = "O(1)";
        stats.description = "Bidirectional bubble sort.";
    }
    
    return stats;
}

SortResult runSort(const std::string& algorithmName, std::vector<int> arr) {
    if (algorithmName == "Bubble Sort") {
        return bubbleSortWithSteps(arr);
    } else if (algorithmName == "Selection Sort") {
        return selectionSortWithSteps(arr);
    } else if (algorithmName == "Insertion Sort") {
        return insertionSortWithSteps(arr);
    } else if (algorithmName == "Quick Sort") {
        return quickSortWithSteps(arr);
    } else if (algorithmName == "Merge Sort") {
        return mergeSortWithSteps(arr);
    } else if (algorithmName == "Heap Sort") {
        return heapSortWithSteps(arr);
    } else if (algorithmName == "Radix Sort") {
        return radixSortWithSteps(arr);
    } else if (algorithmName == "Shell Sort") {
        return shellSortWithSteps(arr);
    } else if (algorithmName == "Counting Sort") {
        return countingSortWithSteps(arr);
    } else if (algorithmName == "Cocktail Shaker Sort") {
        return cocktailSortWithSteps(arr);
    }
    
    // Default to bubble sort
    return bubbleSortWithSteps(arr);
}

} // namespace sorting