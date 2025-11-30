#include <gtest/gtest.h>
#include <vector>
#include <algorithm>
#include <random>
#include "sorting.hpp"

using namespace sorting;

// ============================================
// TEST FIXTURES
// ============================================

class SortingTest : public ::testing::Test {
protected:
    std::vector<int> randomArray;
    std::vector<int> sortedArray;
    std::vector<int> reversedArray;
    std::vector<int> singleElement;
    std::vector<int> emptyArray;
    std::vector<int> duplicatesArray;
    
    void SetUp() override {
        // Random array
        randomArray = {64, 34, 25, 12, 22, 11, 90, 5, 77, 33};
        
        // Sorted array
        sortedArray = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10};
        
        // Reversed array
        reversedArray = {10, 9, 8, 7, 6, 5, 4, 3, 2, 1};
        
        // Single element
        singleElement = {42};
        
        // Empty array
        emptyArray = {};
        
        // Array with duplicates
        duplicatesArray = {5, 3, 8, 3, 5, 2, 8, 5, 1, 3};
    }
    
    bool isSorted(const std::vector<int>& arr) {
        for (size_t i = 1; i < arr.size(); i++) {
            if (arr[i] < arr[i - 1]) return false;
        }
        return true;
    }
    
    std::vector<int> getExpectedSorted(std::vector<int> arr) {
        std::sort(arr.begin(), arr.end());
        return arr;
    }
};

// ============================================
// BUBBLE SORT TESTS
// ============================================

TEST_F(SortingTest, BubbleSort_RandomArray) {
    auto result = bubbleSortWithSteps(randomArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
    EXPECT_EQ(result.sorted_array, getExpectedSorted(randomArray));
    EXPECT_GT(result.stats.comparisons, 0);
    EXPECT_GE(result.stats.swaps, 0);
    EXPECT_FALSE(result.steps.empty());
}

TEST_F(SortingTest, BubbleSort_AlreadySorted) {
    auto result = bubbleSortWithSteps(sortedArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
    EXPECT_EQ(result.sorted_array, sortedArray);
}

TEST_F(SortingTest, BubbleSort_ReversedArray) {
    auto result = bubbleSortWithSteps(reversedArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
    EXPECT_EQ(result.sorted_array, getExpectedSorted(reversedArray));
}

TEST_F(SortingTest, BubbleSort_SingleElement) {
    auto result = bubbleSortWithSteps(singleElement);
    EXPECT_EQ(result.sorted_array, singleElement);
}

TEST_F(SortingTest, BubbleSort_EmptyArray) {
    auto result = bubbleSortWithSteps(emptyArray);
    EXPECT_TRUE(result.sorted_array.empty());
}

TEST_F(SortingTest, BubbleSort_Duplicates) {
    auto result = bubbleSortWithSteps(duplicatesArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
    EXPECT_EQ(result.sorted_array, getExpectedSorted(duplicatesArray));
}

// ============================================
// SELECTION SORT TESTS
// ============================================

TEST_F(SortingTest, SelectionSort_RandomArray) {
    auto result = selectionSortWithSteps(randomArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
    EXPECT_EQ(result.sorted_array, getExpectedSorted(randomArray));
    EXPECT_GT(result.stats.comparisons, 0);
}

TEST_F(SortingTest, SelectionSort_AlreadySorted) {
    auto result = selectionSortWithSteps(sortedArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
}

TEST_F(SortingTest, SelectionSort_ReversedArray) {
    auto result = selectionSortWithSteps(reversedArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
}

TEST_F(SortingTest, SelectionSort_Duplicates) {
    auto result = selectionSortWithSteps(duplicatesArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
    EXPECT_EQ(result.sorted_array, getExpectedSorted(duplicatesArray));
}

// ============================================
// INSERTION SORT TESTS
// ============================================

TEST_F(SortingTest, InsertionSort_RandomArray) {
    auto result = insertionSortWithSteps(randomArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
    EXPECT_EQ(result.sorted_array, getExpectedSorted(randomArray));
}

TEST_F(SortingTest, InsertionSort_AlreadySorted) {
    auto result = insertionSortWithSteps(sortedArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
    // Insertion sort should be fast on sorted arrays
    EXPECT_LT(result.stats.swaps, sortedArray.size());
}

TEST_F(SortingTest, InsertionSort_ReversedArray) {
    auto result = insertionSortWithSteps(reversedArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
}

// ============================================
// QUICK SORT TESTS
// ============================================

TEST_F(SortingTest, QuickSort_RandomArray) {
    auto result = quickSortWithSteps(randomArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
    EXPECT_EQ(result.sorted_array, getExpectedSorted(randomArray));
}

TEST_F(SortingTest, QuickSort_AlreadySorted) {
    auto result = quickSortWithSteps(sortedArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
}

TEST_F(SortingTest, QuickSort_ReversedArray) {
    auto result = quickSortWithSteps(reversedArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
}

TEST_F(SortingTest, QuickSort_EmptyArray) {
    auto result = quickSortWithSteps(emptyArray);
    EXPECT_TRUE(result.sorted_array.empty());
}

TEST_F(SortingTest, QuickSort_Duplicates) {
    auto result = quickSortWithSteps(duplicatesArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
    EXPECT_EQ(result.sorted_array, getExpectedSorted(duplicatesArray));
}

// ============================================
// MERGE SORT TESTS
// ============================================

TEST_F(SortingTest, MergeSort_RandomArray) {
    auto result = mergeSortWithSteps(randomArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
    EXPECT_EQ(result.sorted_array, getExpectedSorted(randomArray));
}

TEST_F(SortingTest, MergeSort_AlreadySorted) {
    auto result = mergeSortWithSteps(sortedArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
}

TEST_F(SortingTest, MergeSort_ReversedArray) {
    auto result = mergeSortWithSteps(reversedArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
}

TEST_F(SortingTest, MergeSort_EmptyArray) {
    auto result = mergeSortWithSteps(emptyArray);
    EXPECT_TRUE(result.sorted_array.empty());
}

TEST_F(SortingTest, MergeSort_Duplicates) {
    auto result = mergeSortWithSteps(duplicatesArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
    EXPECT_EQ(result.sorted_array, getExpectedSorted(duplicatesArray));
}

// ============================================
// HEAP SORT TESTS
// ============================================

TEST_F(SortingTest, HeapSort_RandomArray) {
    auto result = heapSortWithSteps(randomArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
    EXPECT_EQ(result.sorted_array, getExpectedSorted(randomArray));
}

TEST_F(SortingTest, HeapSort_AlreadySorted) {
    auto result = heapSortWithSteps(sortedArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
}

TEST_F(SortingTest, HeapSort_ReversedArray) {
    auto result = heapSortWithSteps(reversedArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
}

TEST_F(SortingTest, HeapSort_Duplicates) {
    auto result = heapSortWithSteps(duplicatesArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
    EXPECT_EQ(result.sorted_array, getExpectedSorted(duplicatesArray));
}

// ============================================
// RADIX SORT TESTS
// ============================================

TEST_F(SortingTest, RadixSort_RandomArray) {
    auto result = radixSortWithSteps(randomArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
    EXPECT_EQ(result.sorted_array, getExpectedSorted(randomArray));
}

TEST_F(SortingTest, RadixSort_AlreadySorted) {
    auto result = radixSortWithSteps(sortedArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
}

TEST_F(SortingTest, RadixSort_EmptyArray) {
    auto result = radixSortWithSteps(emptyArray);
    EXPECT_TRUE(result.sorted_array.empty());
}

// ============================================
// SHELL SORT TESTS
// ============================================

TEST_F(SortingTest, ShellSort_RandomArray) {
    auto result = shellSortWithSteps(randomArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
    EXPECT_EQ(result.sorted_array, getExpectedSorted(randomArray));
}

TEST_F(SortingTest, ShellSort_AlreadySorted) {
    auto result = shellSortWithSteps(sortedArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
}

TEST_F(SortingTest, ShellSort_ReversedArray) {
    auto result = shellSortWithSteps(reversedArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
}

// ============================================
// COUNTING SORT TESTS
// ============================================

TEST_F(SortingTest, CountingSort_RandomArray) {
    auto result = countingSortWithSteps(randomArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
    EXPECT_EQ(result.sorted_array, getExpectedSorted(randomArray));
}

TEST_F(SortingTest, CountingSort_EmptyArray) {
    auto result = countingSortWithSteps(emptyArray);
    EXPECT_TRUE(result.sorted_array.empty());
}

// ============================================
// COCKTAIL SORT TESTS
// ============================================

TEST_F(SortingTest, CocktailSort_RandomArray) {
    auto result = cocktailSortWithSteps(randomArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
    EXPECT_EQ(result.sorted_array, getExpectedSorted(randomArray));
}

TEST_F(SortingTest, CocktailSort_AlreadySorted) {
    auto result = cocktailSortWithSteps(sortedArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
}

// ============================================
// RUN SORT BY NAME TESTS
// ============================================

TEST_F(SortingTest, RunSort_BubbleSort) {
    auto result = runSort("Bubble Sort", randomArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
    EXPECT_EQ(result.stats.algorithm_name, "Bubble Sort");
}

TEST_F(SortingTest, RunSort_QuickSort) {
    auto result = runSort("Quick Sort", randomArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
    EXPECT_EQ(result.stats.algorithm_name, "Quick Sort");
}

TEST_F(SortingTest, RunSort_MergeSort) {
    auto result = runSort("Merge Sort", randomArray);
    EXPECT_TRUE(isSorted(result.sorted_array));
    EXPECT_EQ(result.stats.algorithm_name, "Merge Sort");
}

// ============================================
// UTILITY FUNCTION TESTS
// ============================================

TEST(UtilityTest, GenerateRandomArray) {
    auto arr = generateRandomArray(100, 1, 50);
    EXPECT_EQ(arr.size(), 100);
    for (int val : arr) {
        EXPECT_GE(val, 1);
        EXPECT_LE(val, 50);
    }
}

TEST(UtilityTest, GenerateNearlySortedArray) {
    auto arr = generateNearlySortedArray(100, 5);
    EXPECT_EQ(arr.size(), 100);
    // Should have values 1-100 with some swaps
}

TEST(UtilityTest, GenerateReversedArray) {
    auto arr = generateReversedArray(10);
    EXPECT_EQ(arr.size(), 10);
    EXPECT_EQ(arr[0], 10);
    EXPECT_EQ(arr[9], 1);
}

TEST(UtilityTest, GenerateSortedArray) {
    auto arr = generateSortedArray(10);
    EXPECT_EQ(arr.size(), 10);
    for (int i = 0; i < 10; i++) {
        EXPECT_EQ(arr[i], i + 1);
    }
}

TEST(UtilityTest, GetAlgorithmNames) {
    auto names = getAlgorithmNames();
    EXPECT_GE(names.size(), 10);
    EXPECT_NE(std::find(names.begin(), names.end(), "Bubble Sort"), names.end());
    EXPECT_NE(std::find(names.begin(), names.end(), "Quick Sort"), names.end());
}

TEST(UtilityTest, GetAlgorithmInfo) {
    auto info = getAlgorithmInfo("Bubble Sort");
    EXPECT_EQ(info.algorithm_name, "Bubble Sort");
    EXPECT_FALSE(info.time_complexity_best.empty());
    EXPECT_FALSE(info.time_complexity_avg.empty());
    EXPECT_FALSE(info.time_complexity_worst.empty());
    EXPECT_FALSE(info.space_complexity.empty());
}

// ============================================
// STATS VALIDATION TESTS
// ============================================

TEST_F(SortingTest, Stats_ComparisonCount) {
    // Bubble sort on n elements should have at most n*(n-1)/2 comparisons
    auto result = bubbleSortWithSteps(randomArray);
    int n = randomArray.size();
    EXPECT_LE(result.stats.comparisons, n * (n - 1) / 2);
}

TEST_F(SortingTest, Stats_StepsNotEmpty) {
    auto result = bubbleSortWithSteps(randomArray);
    EXPECT_FALSE(result.steps.empty());
    
    // First step should be initial
    EXPECT_EQ(result.steps.front().action, "initial");
    
    // Last step should be complete
    EXPECT_EQ(result.steps.back().action, "complete");
}

// ============================================
// LARGE ARRAY TESTS
// ============================================

TEST(LargeArrayTest, QuickSort_LargeArray) {
    auto arr = generateRandomArray(1000, 1, 1000);
    auto result = quickSortWithSteps(arr);
    
    EXPECT_TRUE(std::is_sorted(result.sorted_array.begin(), result.sorted_array.end()));
    EXPECT_GT(result.stats.time_ms, 0);
}

TEST(LargeArrayTest, MergeSort_LargeArray) {
    auto arr = generateRandomArray(1000, 1, 1000);
    auto result = mergeSortWithSteps(arr);
    
    EXPECT_TRUE(std::is_sorted(result.sorted_array.begin(), result.sorted_array.end()));
}

TEST(LargeArrayTest, HeapSort_LargeArray) {
    auto arr = generateRandomArray(1000, 1, 1000);
    auto result = heapSortWithSteps(arr);
    
    EXPECT_TRUE(std::is_sorted(result.sorted_array.begin(), result.sorted_array.end()));
}

int main(int argc, char **argv) {
    ::testing::InitGoogleTest(&argc, argv);
    return RUN_ALL_TESTS();
}