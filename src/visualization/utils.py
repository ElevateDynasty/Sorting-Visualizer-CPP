"""Utility functions for the sorting visualizer."""

import random
from typing import List, Tuple
from enum import Enum


class ArrayType(Enum):
    """Types of arrays that can be generated."""
    RANDOM = "random"
    NEARLY_SORTED = "nearly_sorted"
    REVERSED = "reversed"
    SORTED = "sorted"
    FEW_UNIQUE = "few_unique"


def generate_random_array(size: int, min_value: int = 1, max_value: int = 100) -> List[int]:
    """Generate a random array of integers."""
    return [random.randint(min_value, max_value) for _ in range(size)]


def generate_nearly_sorted_array(size: int, swaps: int = 5) -> List[int]:
    """Generate a nearly sorted array with a few random swaps."""
    arr = list(range(1, size + 1))
    for _ in range(swaps):
        i, j = random.randint(0, size - 1), random.randint(0, size - 1)
        arr[i], arr[j] = arr[j], arr[i]
    return arr


def generate_reversed_array(size: int) -> List[int]:
    """Generate a reversed (descending) array."""
    return list(range(size, 0, -1))


def generate_sorted_array(size: int) -> List[int]:
    """Generate a sorted (ascending) array."""
    return list(range(1, size + 1))


def generate_few_unique_array(size: int, unique_count: int = 5) -> List[int]:
    """Generate an array with few unique values."""
    values = [random.randint(1, 100) for _ in range(unique_count)]
    return [random.choice(values) for _ in range(size)]


def generate_array(size: int, array_type: ArrayType = ArrayType.RANDOM) -> List[int]:
    """Generate an array based on the specified type."""
    generators = {
        ArrayType.RANDOM: lambda: generate_random_array(size),
        ArrayType.NEARLY_SORTED: lambda: generate_nearly_sorted_array(size),
        ArrayType.REVERSED: lambda: generate_reversed_array(size),
        ArrayType.SORTED: lambda: generate_sorted_array(size),
        ArrayType.FEW_UNIQUE: lambda: generate_few_unique_array(size),
    }
    return generators.get(array_type, generators[ArrayType.RANDOM])()


def format_array(array: List[int], max_display: int = 20) -> str:
    """Format an array for display, truncating if too long."""
    if len(array) <= max_display:
        return ', '.join(map(str, array))
    half = max_display // 2
    start = ', '.join(map(str, array[:half]))
    end = ', '.join(map(str, array[-half:]))
    return f'{start}, ... , {end}'


def print_array(array: List[int], label: str = "Array") -> None:
    """Print an array with a label."""
    formatted = format_array(array)
    print(f'{label}: [{formatted}]')


def get_color_for_action(action: str) -> Tuple[float, float, float]:
    """Get RGB color tuple for a visualization action."""
    colors = {
        'compare': (1.0, 1.0, 0.0),      # Yellow
        'swap': (1.0, 0.0, 0.0),          # Red
        'sorted': (0.0, 1.0, 0.0),        # Green
        'pivot': (0.5, 0.0, 1.0),         # Purple
        'merge': (0.0, 0.5, 1.0),         # Blue
        'initial': (0.3, 0.6, 1.0),       # Light blue
        'complete': (0.0, 1.0, 0.0),      # Green
        'default': (0.3, 0.6, 1.0),       # Light blue
    }
    return colors.get(action, colors['default'])


def get_hex_color_for_action(action: str) -> str:
    """Get hex color string for a visualization action."""
    colors = {
        'compare': '#FFFF00',    # Yellow
        'swap': '#FF0000',       # Red
        'sorted': '#00FF00',     # Green
        'pivot': '#8000FF',      # Purple
        'merge': '#0080FF',      # Blue
        'initial': '#4D99FF',    # Light blue
        'complete': '#00FF00',   # Green
        'default': '#4D99FF',    # Light blue
    }
    return colors.get(action, colors['default'])


# Algorithm information for Python-only mode
ALGORITHM_INFO = {
    'Bubble Sort': {
        'time_best': 'O(n)',
        'time_avg': 'O(n²)',
        'time_worst': 'O(n²)',
        'space': 'O(1)',
        'description': 'Repeatedly swaps adjacent elements if they are in wrong order.',
        'stable': True
    },
    'Selection Sort': {
        'time_best': 'O(n²)',
        'time_avg': 'O(n²)',
        'time_worst': 'O(n²)',
        'space': 'O(1)',
        'description': 'Finds the minimum element and places it at the beginning.',
        'stable': False
    },
    'Insertion Sort': {
        'time_best': 'O(n)',
        'time_avg': 'O(n²)',
        'time_worst': 'O(n²)',
        'space': 'O(1)',
        'description': 'Builds sorted array one element at a time by inserting each element.',
        'stable': True
    },
    'Quick Sort': {
        'time_best': 'O(n log n)',
        'time_avg': 'O(n log n)',
        'time_worst': 'O(n²)',
        'space': 'O(log n)',
        'description': 'Divide-and-conquer using pivot partitioning.',
        'stable': False
    },
    'Merge Sort': {
        'time_best': 'O(n log n)',
        'time_avg': 'O(n log n)',
        'time_worst': 'O(n log n)',
        'space': 'O(n)',
        'description': 'Divide-and-conquer that divides, sorts, and merges.',
        'stable': True
    },
    'Heap Sort': {
        'time_best': 'O(n log n)',
        'time_avg': 'O(n log n)',
        'time_worst': 'O(n log n)',
        'space': 'O(1)',
        'description': 'Uses binary heap data structure to sort elements.',
        'stable': False
    },
    'Radix Sort': {
        'time_best': 'O(nk)',
        'time_avg': 'O(nk)',
        'time_worst': 'O(nk)',
        'space': 'O(n + k)',
        'description': 'Non-comparative sort using digit grouping.',
        'stable': True
    },
    'Shell Sort': {
        'time_best': 'O(n log n)',
        'time_avg': 'O(n^1.5)',
        'time_worst': 'O(n²)',
        'space': 'O(1)',
        'description': 'Generalization of insertion sort with gap sequences.',
        'stable': False
    },
    'Counting Sort': {
        'time_best': 'O(n + k)',
        'time_avg': 'O(n + k)',
        'time_worst': 'O(n + k)',
        'space': 'O(k)',
        'description': 'Non-comparative sort counting element occurrences.',
        'stable': True
    },
    'Cocktail Shaker Sort': {
        'time_best': 'O(n)',
        'time_avg': 'O(n²)',
        'time_worst': 'O(n²)',
        'space': 'O(1)',
        'description': 'Bidirectional bubble sort.',
        'stable': True
    }
}


def get_algorithm_names() -> List[str]:
    """Get list of available algorithm names."""
    return list(ALGORITHM_INFO.keys())


def get_algorithm_info(name: str) -> dict:
    """Get information about an algorithm."""
    return ALGORITHM_INFO.get(name, {})