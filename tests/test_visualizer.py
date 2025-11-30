#!/usr/bin/env python3
"""
Unit tests for the Sorting Visualizer Python components.
"""

import unittest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src', 'visualization'))

from utils import (
    generate_random_array,
    generate_nearly_sorted_array,
    generate_reversed_array,
    generate_sorted_array,
    generate_few_unique_array,
    generate_array,
    ArrayType,
    format_array,
    get_color_for_action,
    get_hex_color_for_action,
    get_algorithm_names,
    get_algorithm_info,
    ALGORITHM_INFO
)

from visualizer import (
    bubble_sort_py,
    selection_sort_py,
    insertion_sort_py,
    quick_sort_py,
    merge_sort_py,
    heap_sort_py,
    shell_sort_py,
    cocktail_sort_py,
    radix_sort_py,
    counting_sort_py,
    run_sort,
    SortStep,
    SortStats,
    SortResult,
    Visualizer
)


class TestArrayGeneration(unittest.TestCase):
    """Tests for array generation utilities."""

    def test_generate_random_array_size(self):
        """Test that random array has correct size."""
        arr = generate_random_array(50)
        self.assertEqual(len(arr), 50)

    def test_generate_random_array_range(self):
        """Test that random array values are in range."""
        arr = generate_random_array(100, 10, 50)
        for val in arr:
            self.assertGreaterEqual(val, 10)
            self.assertLessEqual(val, 50)

    def test_generate_nearly_sorted_array(self):
        """Test nearly sorted array generation."""
        arr = generate_nearly_sorted_array(100, 5)
        self.assertEqual(len(arr), 100)
        # Should have all values from 1 to 100
        self.assertEqual(sorted(arr), list(range(1, 101)))

    def test_generate_reversed_array(self):
        """Test reversed array generation."""
        arr = generate_reversed_array(10)
        self.assertEqual(arr, [10, 9, 8, 7, 6, 5, 4, 3, 2, 1])

    def test_generate_sorted_array(self):
        """Test sorted array generation."""
        arr = generate_sorted_array(10)
        self.assertEqual(arr, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

    def test_generate_few_unique_array(self):
        """Test few unique values array generation."""
        arr = generate_few_unique_array(100, 5)
        self.assertEqual(len(arr), 100)
        unique_values = set(arr)
        self.assertLessEqual(len(unique_values), 5)

    def test_generate_array_with_type(self):
        """Test generate_array with different types."""
        arr_random = generate_array(50, ArrayType.RANDOM)
        self.assertEqual(len(arr_random), 50)
        
        arr_sorted = generate_array(50, ArrayType.SORTED)
        self.assertEqual(arr_sorted, list(range(1, 51)))


class TestFormatting(unittest.TestCase):
    """Tests for formatting utilities."""

    def test_format_array_short(self):
        """Test formatting short arrays."""
        arr = [1, 2, 3, 4, 5]
        result = format_array(arr)
        self.assertEqual(result, '1, 2, 3, 4, 5')

    def test_format_array_long(self):
        """Test formatting long arrays (truncated)."""
        arr = list(range(1, 51))
        result = format_array(arr, max_display=10)
        self.assertIn('...', result)

    def test_get_color_for_action(self):
        """Test color mapping for actions."""
        self.assertEqual(get_color_for_action('compare'), (1.0, 1.0, 0.0))
        self.assertEqual(get_color_for_action('swap'), (1.0, 0.0, 0.0))
        self.assertEqual(get_color_for_action('sorted'), (0.0, 1.0, 0.0))

    def test_get_hex_color_for_action(self):
        """Test hex color mapping for actions."""
        self.assertEqual(get_hex_color_for_action('compare'), '#FFFF00')
        self.assertEqual(get_hex_color_for_action('swap'), '#FF0000')
        self.assertEqual(get_hex_color_for_action('sorted'), '#00FF00')


class TestAlgorithmInfo(unittest.TestCase):
    """Tests for algorithm information."""

    def test_get_algorithm_names(self):
        """Test getting list of algorithm names."""
        names = get_algorithm_names()
        self.assertIn('Bubble Sort', names)
        self.assertIn('Quick Sort', names)
        self.assertIn('Merge Sort', names)
        self.assertIn('Heap Sort', names)
        self.assertGreaterEqual(len(names), 10)

    def test_get_algorithm_info(self):
        """Test getting algorithm info."""
        info = get_algorithm_info('Bubble Sort')
        self.assertIn('time_best', info)
        self.assertIn('time_avg', info)
        self.assertIn('time_worst', info)
        self.assertIn('space', info)
        self.assertIn('description', info)

    def test_algorithm_info_completeness(self):
        """Test that all algorithms have complete info."""
        for name in get_algorithm_names():
            info = get_algorithm_info(name)
            self.assertTrue(info, f"Missing info for {name}")


class TestSortingAlgorithms(unittest.TestCase):
    """Tests for Python sorting algorithm implementations."""

    def setUp(self):
        """Set up test arrays."""
        self.random_array = [64, 34, 25, 12, 22, 11, 90, 5, 77, 33]
        self.sorted_array = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        self.reversed_array = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
        self.single_element = [42]
        self.empty_array = []
        self.duplicates_array = [5, 3, 8, 3, 5, 2, 8, 5, 1, 3]

    def _test_sort_function(self, sort_func, name):
        """Helper to test a sorting function."""
        # Test random array
        result = sort_func(self.random_array.copy())
        self.assertEqual(result.sorted_array, sorted(self.random_array))
        self.assertIsInstance(result.stats.comparisons, int)
        self.assertIsInstance(result.stats.swaps, int)
        self.assertGreater(len(result.steps), 0)
        
        # Test already sorted
        result = sort_func(self.sorted_array.copy())
        self.assertEqual(result.sorted_array, self.sorted_array)
        
        # Test reversed
        result = sort_func(self.reversed_array.copy())
        self.assertEqual(result.sorted_array, sorted(self.reversed_array))
        
        # Test duplicates
        result = sort_func(self.duplicates_array.copy())
        self.assertEqual(result.sorted_array, sorted(self.duplicates_array))

    def test_bubble_sort(self):
        """Test bubble sort."""
        self._test_sort_function(bubble_sort_py, 'Bubble Sort')

    def test_selection_sort(self):
        """Test selection sort."""
        self._test_sort_function(selection_sort_py, 'Selection Sort')

    def test_insertion_sort(self):
        """Test insertion sort."""
        self._test_sort_function(insertion_sort_py, 'Insertion Sort')

    def test_quick_sort(self):
        """Test quick sort."""
        self._test_sort_function(quick_sort_py, 'Quick Sort')

    def test_merge_sort(self):
        """Test merge sort."""
        self._test_sort_function(merge_sort_py, 'Merge Sort')

    def test_heap_sort(self):
        """Test heap sort."""
        self._test_sort_function(heap_sort_py, 'Heap Sort')

    def test_shell_sort(self):
        """Test shell sort."""
        self._test_sort_function(shell_sort_py, 'Shell Sort')

    def test_cocktail_sort(self):
        """Test cocktail shaker sort."""
        self._test_sort_function(cocktail_sort_py, 'Cocktail Shaker Sort')

    def test_radix_sort(self):
        """Test radix sort."""
        result = radix_sort_py(self.random_array.copy())
        self.assertEqual(result.sorted_array, sorted(self.random_array))

    def test_counting_sort(self):
        """Test counting sort."""
        result = counting_sort_py(self.random_array.copy())
        self.assertEqual(result.sorted_array, sorted(self.random_array))

    def test_empty_array(self):
        """Test sorting empty arrays."""
        for sort_func in [bubble_sort_py, selection_sort_py, quick_sort_py, merge_sort_py]:
            result = sort_func([])
            self.assertEqual(result.sorted_array, [])

    def test_single_element(self):
        """Test sorting single element arrays."""
        result = bubble_sort_py([42])
        self.assertEqual(result.sorted_array, [42])


class TestRunSort(unittest.TestCase):
    """Tests for the run_sort function."""

    def test_run_sort_by_name(self):
        """Test running sorts by algorithm name."""
        arr = [5, 3, 8, 1, 9, 2]
        
        for algo_name in get_algorithm_names():
            result = run_sort(algo_name, arr.copy())
            self.assertEqual(result.sorted_array, sorted(arr), f"Failed for {algo_name}")

    def test_run_sort_stats(self):
        """Test that run_sort returns proper stats."""
        arr = [5, 3, 8, 1, 9, 2]
        result = run_sort('Bubble Sort', arr)
        
        self.assertEqual(result.stats.algorithm_name, 'Bubble Sort')
        self.assertGreater(result.stats.comparisons, 0)
        self.assertGreaterEqual(result.stats.time_ms, 0)


class TestSortResult(unittest.TestCase):
    """Tests for SortResult dataclass."""

    def test_sort_result_structure(self):
        """Test SortResult has correct structure."""
        result = bubble_sort_py([3, 1, 2])
        
        self.assertIsInstance(result.sorted_array, list)
        self.assertIsInstance(result.steps, list)
        self.assertIsInstance(result.stats, SortStats)

    def test_sort_steps_structure(self):
        """Test that steps have correct structure."""
        result = bubble_sort_py([3, 1, 2])
        
        for step in result.steps:
            self.assertIsInstance(step.array_state, list)
            self.assertIsInstance(step.index1, int)
            self.assertIsInstance(step.index2, int)
            self.assertIsInstance(step.action, str)

    def test_sort_stats_structure(self):
        """Test that stats have correct structure."""
        result = bubble_sort_py([3, 1, 2])
        stats = result.stats
        
        self.assertIsInstance(stats.comparisons, int)
        self.assertIsInstance(stats.swaps, int)
        self.assertIsInstance(stats.array_accesses, int)
        self.assertIsInstance(stats.time_ms, float)
        self.assertIsInstance(stats.algorithm_name, str)


class TestVisualizerClass(unittest.TestCase):
    """Tests for the legacy Visualizer class."""

    def test_visualizer_initialization(self):
        """Test Visualizer can be initialized."""
        vis = Visualizer()
        self.assertIsNotNone(vis)

    def test_visualizer_reset(self):
        """Test Visualizer reset method."""
        vis = Visualizer()
        vis.is_rendered = True
        vis.is_running = True
        vis.reset()
        self.assertFalse(vis.is_rendered)
        self.assertFalse(vis.is_running)

    def test_visualizer_render(self):
        """Test Visualizer render method."""
        vis = Visualizer()
        vis.render([5, 3, 8, 6, 2])
        self.assertTrue(vis.is_rendered)

    def test_visualizer_handle_input(self):
        """Test Visualizer handle_user_input method."""
        vis = Visualizer()
        vis.handle_user_input('start')
        self.assertTrue(vis.is_running)


class TestLargeArrays(unittest.TestCase):
    """Performance tests with larger arrays."""

    def test_large_array_sorting(self):
        """Test sorting large arrays."""
        arr = generate_random_array(500)
        
        # Test a few algorithms with large arrays
        result = quick_sort_py(arr.copy())
        self.assertEqual(result.sorted_array, sorted(arr))
        
        result = merge_sort_py(arr.copy())
        self.assertEqual(result.sorted_array, sorted(arr))
        
        result = heap_sort_py(arr.copy())
        self.assertEqual(result.sorted_array, sorted(arr))

    def test_sorting_consistency(self):
        """Test that all algorithms produce same result."""
        arr = generate_random_array(100)
        expected = sorted(arr)
        
        algorithms = [
            bubble_sort_py, selection_sort_py, insertion_sort_py,
            quick_sort_py, merge_sort_py, heap_sort_py,
            shell_sort_py, cocktail_sort_py
        ]
        
        for algo in algorithms:
            result = algo(arr.copy())
            self.assertEqual(result.sorted_array, expected, f"Failed for {algo.__name__}")


if __name__ == '__main__':
    unittest.main()