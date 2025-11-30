"""
Sorting Visualizer - Main visualization module using matplotlib.

This module provides a graphical interface to visualize sorting algorithms
with real-time animation, speed control, and statistics display.
"""

import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.widgets import Slider, Button, RadioButtons
import numpy as np
from typing import List, Dict, Any, Optional, Callable, Tuple
import time
from dataclasses import dataclass
from enum import Enum

from utils import (
    generate_array, ArrayType, get_color_for_action,
    get_algorithm_names, get_algorithm_info, ALGORITHM_INFO
)

# Try to import C++ module, fall back to Python implementations
try:
    import sorting_cpp
    USE_CPP = True
    print("Using C++ sorting algorithms for better performance")
except ImportError:
    USE_CPP = False
    print("C++ module not found, using Python implementations")


@dataclass
class SortStep:
    """Represents a single step in the sorting process."""
    array_state: List[int]
    index1: int = -1
    index2: int = -1
    action: str = ""


@dataclass  
class SortStats:
    """Statistics for a sorting run."""
    comparisons: int = 0
    swaps: int = 0
    array_accesses: int = 0
    time_ms: float = 0.0
    algorithm_name: str = ""
    time_complexity_best: str = ""
    time_complexity_avg: str = ""
    time_complexity_worst: str = ""
    space_complexity: str = ""
    description: str = ""


@dataclass
class SortResult:
    """Result of a sorting operation with steps for visualization."""
    sorted_array: List[int]
    steps: List[SortStep]
    stats: SortStats


# ============================================================================
# PYTHON SORTING IMPLEMENTATIONS (fallback when C++ not available)
# ============================================================================

def bubble_sort_py(arr: List[int]) -> SortResult:
    """Bubble sort with step tracking."""
    arr = arr.copy()
    steps = [SortStep(arr.copy(), -1, -1, "initial")]
    stats = SortStats(algorithm_name="Bubble Sort")
    
    n = len(arr)
    start_time = time.perf_counter()
    
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            stats.comparisons += 1
            stats.array_accesses += 2
            steps.append(SortStep(arr.copy(), j, j + 1, "compare"))
            
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                stats.swaps += 1
                stats.array_accesses += 4
                steps.append(SortStep(arr.copy(), j, j + 1, "swap"))
                swapped = True
        
        steps.append(SortStep(arr.copy(), n - i - 1, -1, "sorted"))
        if not swapped:
            break
    
    stats.time_ms = (time.perf_counter() - start_time) * 1000
    steps.append(SortStep(arr.copy(), -1, -1, "complete"))
    
    info = ALGORITHM_INFO["Bubble Sort"]
    stats.time_complexity_best = info['time_best']
    stats.time_complexity_avg = info['time_avg']
    stats.time_complexity_worst = info['time_worst']
    stats.space_complexity = info['space']
    stats.description = info['description']
    
    return SortResult(arr, steps, stats)


def selection_sort_py(arr: List[int]) -> SortResult:
    """Selection sort with step tracking."""
    arr = arr.copy()
    steps = [SortStep(arr.copy(), -1, -1, "initial")]
    stats = SortStats(algorithm_name="Selection Sort")
    
    n = len(arr)
    start_time = time.perf_counter()
    
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            stats.comparisons += 1
            stats.array_accesses += 2
            steps.append(SortStep(arr.copy(), min_idx, j, "compare"))
            
            if arr[j] < arr[min_idx]:
                min_idx = j
        
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            stats.swaps += 1
            stats.array_accesses += 4
            steps.append(SortStep(arr.copy(), i, min_idx, "swap"))
        
        steps.append(SortStep(arr.copy(), i, -1, "sorted"))
    
    stats.time_ms = (time.perf_counter() - start_time) * 1000
    steps.append(SortStep(arr.copy(), -1, -1, "complete"))
    
    info = ALGORITHM_INFO["Selection Sort"]
    stats.time_complexity_best = info['time_best']
    stats.time_complexity_avg = info['time_avg']
    stats.time_complexity_worst = info['time_worst']
    stats.space_complexity = info['space']
    stats.description = info['description']
    
    return SortResult(arr, steps, stats)


def insertion_sort_py(arr: List[int]) -> SortResult:
    """Insertion sort with step tracking."""
    arr = arr.copy()
    steps = [SortStep(arr.copy(), -1, -1, "initial")]
    stats = SortStats(algorithm_name="Insertion Sort")
    
    n = len(arr)
    start_time = time.perf_counter()
    
    for i in range(1, n):
        key = arr[i]
        stats.array_accesses += 1
        steps.append(SortStep(arr.copy(), i, -1, "pivot"))
        
        j = i - 1
        while j >= 0 and arr[j] > key:
            stats.comparisons += 1
            stats.array_accesses += 2
            steps.append(SortStep(arr.copy(), j, j + 1, "compare"))
            
            arr[j + 1] = arr[j]
            stats.swaps += 1
            stats.array_accesses += 2
            steps.append(SortStep(arr.copy(), j, j + 1, "swap"))
            j -= 1
        
        if j >= 0:
            stats.comparisons += 1
            stats.array_accesses += 1
        
        arr[j + 1] = key
        stats.array_accesses += 1
        steps.append(SortStep(arr.copy(), j + 1, -1, "sorted"))
    
    stats.time_ms = (time.perf_counter() - start_time) * 1000
    steps.append(SortStep(arr.copy(), -1, -1, "complete"))
    
    info = ALGORITHM_INFO["Insertion Sort"]
    stats.time_complexity_best = info['time_best']
    stats.time_complexity_avg = info['time_avg']
    stats.time_complexity_worst = info['time_worst']
    stats.space_complexity = info['space']
    stats.description = info['description']
    
    return SortResult(arr, steps, stats)


def quick_sort_py(arr: List[int]) -> SortResult:
    """Quick sort with step tracking."""
    arr = arr.copy()
    steps = [SortStep(arr.copy(), -1, -1, "initial")]
    stats = SortStats(algorithm_name="Quick Sort")
    
    start_time = time.perf_counter()
    
    def partition(low: int, high: int) -> int:
        pivot = arr[high]
        stats.array_accesses += 1
        steps.append(SortStep(arr.copy(), high, -1, "pivot"))
        
        i = low - 1
        for j in range(low, high):
            stats.comparisons += 1
            stats.array_accesses += 1
            steps.append(SortStep(arr.copy(), j, high, "compare"))
            
            if arr[j] < pivot:
                i += 1
                if i != j:
                    arr[i], arr[j] = arr[j], arr[i]
                    stats.swaps += 1
                    stats.array_accesses += 4
                    steps.append(SortStep(arr.copy(), i, j, "swap"))
        
        if i + 1 != high:
            arr[i + 1], arr[high] = arr[high], arr[i + 1]
            stats.swaps += 1
            stats.array_accesses += 4
            steps.append(SortStep(arr.copy(), i + 1, high, "swap"))
        
        steps.append(SortStep(arr.copy(), i + 1, -1, "sorted"))
        return i + 1
    
    def quicksort_recursive(low: int, high: int):
        if low < high:
            pi = partition(low, high)
            quicksort_recursive(low, pi - 1)
            quicksort_recursive(pi + 1, high)
    
    if arr:
        quicksort_recursive(0, len(arr) - 1)
    
    stats.time_ms = (time.perf_counter() - start_time) * 1000
    steps.append(SortStep(arr.copy(), -1, -1, "complete"))
    
    info = ALGORITHM_INFO["Quick Sort"]
    stats.time_complexity_best = info['time_best']
    stats.time_complexity_avg = info['time_avg']
    stats.time_complexity_worst = info['time_worst']
    stats.space_complexity = info['space']
    stats.description = info['description']
    
    return SortResult(arr, steps, stats)


def merge_sort_py(arr: List[int]) -> SortResult:
    """Merge sort with step tracking."""
    arr = arr.copy()
    steps = [SortStep(arr.copy(), -1, -1, "initial")]
    stats = SortStats(algorithm_name="Merge Sort")
    
    start_time = time.perf_counter()
    
    def merge(left: int, mid: int, right: int):
        L = arr[left:mid + 1]
        R = arr[mid + 1:right + 1]
        stats.array_accesses += (mid - left + 1) + (right - mid)
        
        i = j = 0
        k = left
        
        while i < len(L) and j < len(R):
            stats.comparisons += 1
            steps.append(SortStep(arr.copy(), left + i, mid + 1 + j, "compare"))
            
            if L[i] <= R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            stats.array_accesses += 1
            steps.append(SortStep(arr.copy(), k, -1, "merge"))
            k += 1
        
        while i < len(L):
            arr[k] = L[i]
            stats.array_accesses += 1
            steps.append(SortStep(arr.copy(), k, -1, "merge"))
            i += 1
            k += 1
        
        while j < len(R):
            arr[k] = R[j]
            stats.array_accesses += 1
            steps.append(SortStep(arr.copy(), k, -1, "merge"))
            j += 1
            k += 1
    
    def merge_sort_recursive(left: int, right: int):
        if left < right:
            mid = (left + right) // 2
            merge_sort_recursive(left, mid)
            merge_sort_recursive(mid + 1, right)
            merge(left, mid, right)
    
    if arr:
        merge_sort_recursive(0, len(arr) - 1)
    
    stats.time_ms = (time.perf_counter() - start_time) * 1000
    steps.append(SortStep(arr.copy(), -1, -1, "complete"))
    
    info = ALGORITHM_INFO["Merge Sort"]
    stats.time_complexity_best = info['time_best']
    stats.time_complexity_avg = info['time_avg']
    stats.time_complexity_worst = info['time_worst']
    stats.space_complexity = info['space']
    stats.description = info['description']
    
    return SortResult(arr, steps, stats)


def heap_sort_py(arr: List[int]) -> SortResult:
    """Heap sort with step tracking."""
    arr = arr.copy()
    steps = [SortStep(arr.copy(), -1, -1, "initial")]
    stats = SortStats(algorithm_name="Heap Sort")
    
    n = len(arr)
    start_time = time.perf_counter()
    
    def heapify(n: int, i: int):
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2
        
        if left < n:
            stats.comparisons += 1
            stats.array_accesses += 2
            steps.append(SortStep(arr.copy(), left, largest, "compare"))
            if arr[left] > arr[largest]:
                largest = left
        
        if right < n:
            stats.comparisons += 1
            stats.array_accesses += 2
            steps.append(SortStep(arr.copy(), right, largest, "compare"))
            if arr[right] > arr[largest]:
                largest = right
        
        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            stats.swaps += 1
            stats.array_accesses += 4
            steps.append(SortStep(arr.copy(), i, largest, "swap"))
            heapify(n, largest)
    
    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)
    
    # Extract elements
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        stats.swaps += 1
        stats.array_accesses += 4
        steps.append(SortStep(arr.copy(), 0, i, "swap"))
        steps.append(SortStep(arr.copy(), i, -1, "sorted"))
        heapify(i, 0)
    
    stats.time_ms = (time.perf_counter() - start_time) * 1000
    steps.append(SortStep(arr.copy(), -1, -1, "complete"))
    
    info = ALGORITHM_INFO["Heap Sort"]
    stats.time_complexity_best = info['time_best']
    stats.time_complexity_avg = info['time_avg']
    stats.time_complexity_worst = info['time_worst']
    stats.space_complexity = info['space']
    stats.description = info['description']
    
    return SortResult(arr, steps, stats)


def shell_sort_py(arr: List[int]) -> SortResult:
    """Shell sort with step tracking."""
    arr = arr.copy()
    steps = [SortStep(arr.copy(), -1, -1, "initial")]
    stats = SortStats(algorithm_name="Shell Sort")
    
    n = len(arr)
    start_time = time.perf_counter()
    
    gap = n // 2
    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            stats.array_accesses += 1
            j = i
            
            while j >= gap:
                stats.comparisons += 1
                stats.array_accesses += 1
                steps.append(SortStep(arr.copy(), j, j - gap, "compare"))
                
                if arr[j - gap] > temp:
                    arr[j] = arr[j - gap]
                    stats.swaps += 1
                    stats.array_accesses += 2
                    steps.append(SortStep(arr.copy(), j, j - gap, "swap"))
                    j -= gap
                else:
                    break
            
            arr[j] = temp
            stats.array_accesses += 1
        
        gap //= 2
    
    stats.time_ms = (time.perf_counter() - start_time) * 1000
    steps.append(SortStep(arr.copy(), -1, -1, "complete"))
    
    info = ALGORITHM_INFO["Shell Sort"]
    stats.time_complexity_best = info['time_best']
    stats.time_complexity_avg = info['time_avg']
    stats.time_complexity_worst = info['time_worst']
    stats.space_complexity = info['space']
    stats.description = info['description']
    
    return SortResult(arr, steps, stats)


def cocktail_sort_py(arr: List[int]) -> SortResult:
    """Cocktail shaker sort with step tracking."""
    arr = arr.copy()
    steps = [SortStep(arr.copy(), -1, -1, "initial")]
    stats = SortStats(algorithm_name="Cocktail Shaker Sort")
    
    n = len(arr)
    start_time = time.perf_counter()
    
    swapped = True
    start_idx = 0
    end_idx = n - 1
    
    while swapped:
        swapped = False
        
        # Forward pass
        for i in range(start_idx, end_idx):
            stats.comparisons += 1
            stats.array_accesses += 2
            steps.append(SortStep(arr.copy(), i, i + 1, "compare"))
            
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                stats.swaps += 1
                stats.array_accesses += 4
                steps.append(SortStep(arr.copy(), i, i + 1, "swap"))
                swapped = True
        
        if not swapped:
            break
        
        steps.append(SortStep(arr.copy(), end_idx, -1, "sorted"))
        end_idx -= 1
        swapped = False
        
        # Backward pass
        for i in range(end_idx - 1, start_idx - 1, -1):
            stats.comparisons += 1
            stats.array_accesses += 2
            steps.append(SortStep(arr.copy(), i, i + 1, "compare"))
            
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                stats.swaps += 1
                stats.array_accesses += 4
                steps.append(SortStep(arr.copy(), i, i + 1, "swap"))
                swapped = True
        
        steps.append(SortStep(arr.copy(), start_idx, -1, "sorted"))
        start_idx += 1
    
    stats.time_ms = (time.perf_counter() - start_time) * 1000
    steps.append(SortStep(arr.copy(), -1, -1, "complete"))
    
    info = ALGORITHM_INFO["Cocktail Shaker Sort"]
    stats.time_complexity_best = info['time_best']
    stats.time_complexity_avg = info['time_avg']
    stats.time_complexity_worst = info['time_worst']
    stats.space_complexity = info['space']
    stats.description = info['description']
    
    return SortResult(arr, steps, stats)


def radix_sort_py(arr: List[int]) -> SortResult:
    """Radix sort with step tracking."""
    arr = arr.copy()
    steps = [SortStep(arr.copy(), -1, -1, "initial")]
    stats = SortStats(algorithm_name="Radix Sort")
    
    if not arr:
        return SortResult(arr, steps, stats)
    
    start_time = time.perf_counter()
    max_val = max(arr)
    stats.array_accesses += len(arr)
    
    exp = 1
    while max_val // exp > 0:
        output = [0] * len(arr)
        count = [0] * 10
        
        for i in range(len(arr)):
            index = arr[i] // exp
            count[index % 10] += 1
            stats.array_accesses += 1
            steps.append(SortStep(arr.copy(), i, -1, "compare"))
        
        for i in range(1, 10):
            count[i] += count[i - 1]
        
        for i in range(len(arr) - 1, -1, -1):
            index = arr[i] // exp
            output[count[index % 10] - 1] = arr[i]
            count[index % 10] -= 1
            stats.array_accesses += 2
        
        arr = output
        stats.swaps += len(arr)
        steps.append(SortStep(arr.copy(), -1, -1, "merge"))
        exp *= 10
    
    stats.time_ms = (time.perf_counter() - start_time) * 1000
    steps.append(SortStep(arr.copy(), -1, -1, "complete"))
    
    info = ALGORITHM_INFO["Radix Sort"]
    stats.time_complexity_best = info['time_best']
    stats.time_complexity_avg = info['time_avg']
    stats.time_complexity_worst = info['time_worst']
    stats.space_complexity = info['space']
    stats.description = info['description']
    
    return SortResult(arr, steps, stats)


def counting_sort_py(arr: List[int]) -> SortResult:
    """Counting sort with step tracking."""
    arr = arr.copy()
    steps = [SortStep(arr.copy(), -1, -1, "initial")]
    stats = SortStats(algorithm_name="Counting Sort")
    
    if not arr:
        return SortResult(arr, steps, stats)
    
    start_time = time.perf_counter()
    
    max_val = max(arr)
    min_val = min(arr)
    stats.array_accesses += 2 * len(arr)
    
    range_val = max_val - min_val + 1
    count = [0] * range_val
    output = [0] * len(arr)
    
    for i in range(len(arr)):
        count[arr[i] - min_val] += 1
        stats.array_accesses += 1
        steps.append(SortStep(arr.copy(), i, -1, "compare"))
    
    for i in range(1, range_val):
        count[i] += count[i - 1]
    
    for i in range(len(arr) - 1, -1, -1):
        output[count[arr[i] - min_val] - 1] = arr[i]
        count[arr[i] - min_val] -= 1
        stats.array_accesses += 2
    
    arr = output
    stats.swaps = len(arr)
    
    stats.time_ms = (time.perf_counter() - start_time) * 1000
    steps.append(SortStep(arr.copy(), -1, -1, "complete"))
    
    info = ALGORITHM_INFO["Counting Sort"]
    stats.time_complexity_best = info['time_best']
    stats.time_complexity_avg = info['time_avg']
    stats.time_complexity_worst = info['time_worst']
    stats.space_complexity = info['space']
    stats.description = info['description']
    
    return SortResult(arr, steps, stats)


# Map algorithm names to functions
PYTHON_SORT_FUNCTIONS = {
    'Bubble Sort': bubble_sort_py,
    'Selection Sort': selection_sort_py,
    'Insertion Sort': insertion_sort_py,
    'Quick Sort': quick_sort_py,
    'Merge Sort': merge_sort_py,
    'Heap Sort': heap_sort_py,
    'Shell Sort': shell_sort_py,
    'Cocktail Shaker Sort': cocktail_sort_py,
    'Radix Sort': radix_sort_py,
    'Counting Sort': counting_sort_py,
}


def run_sort(algorithm_name: str, arr: List[int]) -> SortResult:
    """Run a sorting algorithm by name, using C++ if available."""
    if USE_CPP:
        try:
            cpp_result = sorting_cpp.run_sort(algorithm_name, arr)
            # Convert C++ result to Python dataclass
            steps = [
                SortStep(
                    array_state=list(step.array_state),
                    index1=step.index1,
                    index2=step.index2,
                    action=step.action
                )
                for step in cpp_result.steps
            ]
            stats = SortStats(
                comparisons=cpp_result.stats.comparisons,
                swaps=cpp_result.stats.swaps,
                array_accesses=cpp_result.stats.array_accesses,
                time_ms=cpp_result.stats.time_ms,
                algorithm_name=cpp_result.stats.algorithm_name,
                time_complexity_best=cpp_result.stats.time_complexity_best,
                time_complexity_avg=cpp_result.stats.time_complexity_avg,
                time_complexity_worst=cpp_result.stats.time_complexity_worst,
                space_complexity=cpp_result.stats.space_complexity,
                description=cpp_result.stats.description
            )
            return SortResult(list(cpp_result.sorted_array), steps, stats)
        except Exception as e:
            print(f"C++ sorting failed, falling back to Python: {e}")
    
    # Fall back to Python implementation
    if algorithm_name in PYTHON_SORT_FUNCTIONS:
        return PYTHON_SORT_FUNCTIONS[algorithm_name](arr)
    else:
        return bubble_sort_py(arr)


# ============================================================================
# VISUALIZATION CLASS
# ============================================================================

class SortingVisualizer:
    """Main visualizer class for sorting algorithms."""
    
    def __init__(self, array_size: int = 50, array_type: ArrayType = ArrayType.RANDOM):
        self.array_size = array_size
        self.array_type = array_type
        self.array = generate_array(array_size, array_type)
        self.original_array = self.array.copy()
        
        self.current_algorithm = "Bubble Sort"
        self.speed = 50  # milliseconds per frame
        self.is_sorting = False
        self.is_paused = False
        
        self.steps: List[SortStep] = []
        self.current_step = 0
        self.stats: Optional[SortStats] = None
        
        self.fig = None
        self.ax_bars = None
        self.ax_stats = None
        self.bars = None
        self.anim = None
        
        self._setup_figure()
    
    def _setup_figure(self):
        """Set up the matplotlib figure and axes."""
        plt.style.use('dark_background')
        
        self.fig = plt.figure(figsize=(14, 8))
        self.fig.suptitle('Sorting Algorithm Visualizer', fontsize=16, fontweight='bold')
        
        # Main visualization area
        self.ax_bars = self.fig.add_axes([0.05, 0.35, 0.65, 0.55])
        self.ax_bars.set_xlim(-0.5, self.array_size - 0.5)
        self.ax_bars.set_ylim(0, max(self.array) * 1.1 if self.array else 100)
        self.ax_bars.set_title(f'{self.current_algorithm}', fontsize=12)
        self.ax_bars.set_xlabel('Index')
        self.ax_bars.set_ylabel('Value')
        
        # Create bars
        self.bars = self.ax_bars.bar(
            range(len(self.array)), 
            self.array, 
            color='#4D99FF',
            edgecolor='white',
            linewidth=0.5
        )
        
        # Stats panel
        self.ax_stats = self.fig.add_axes([0.72, 0.35, 0.26, 0.55])
        self.ax_stats.axis('off')
        self._update_stats_display()
        
        # Controls
        self._setup_controls()
    
    def _setup_controls(self):
        """Set up control widgets."""
        # Speed slider
        ax_speed = self.fig.add_axes([0.1, 0.15, 0.35, 0.03])
        self.speed_slider = Slider(
            ax_speed, 'Speed', 1, 200, valinit=self.speed,
            valstep=1, color='#4D99FF'
        )
        self.speed_slider.on_changed(self._on_speed_change)
        
        # Array size slider
        ax_size = self.fig.add_axes([0.1, 0.10, 0.35, 0.03])
        self.size_slider = Slider(
            ax_size, 'Array Size', 10, 200, valinit=self.array_size,
            valstep=5, color='#4D99FF'
        )
        self.size_slider.on_changed(self._on_size_change)
        
        # Buttons
        ax_start = self.fig.add_axes([0.55, 0.12, 0.1, 0.05])
        self.btn_start = Button(ax_start, 'Start', color='#2ECC71', hovercolor='#27AE60')
        self.btn_start.on_clicked(self._on_start)
        
        ax_reset = self.fig.add_axes([0.66, 0.12, 0.1, 0.05])
        self.btn_reset = Button(ax_reset, 'Reset', color='#E74C3C', hovercolor='#C0392B')
        self.btn_reset.on_clicked(self._on_reset)
        
        ax_generate = self.fig.add_axes([0.77, 0.12, 0.12, 0.05])
        self.btn_generate = Button(ax_generate, 'New Array', color='#3498DB', hovercolor='#2980B9')
        self.btn_generate.on_clicked(self._on_generate)
        
        # Algorithm selection
        ax_algo = self.fig.add_axes([0.55, 0.02, 0.35, 0.08])
        ax_algo.axis('off')
        ax_algo.text(0, 0.5, 'Algorithm: ', transform=ax_algo.transAxes, fontsize=10)
        
        # Create algorithm buttons
        algorithms = ['Bubble', 'Selection', 'Insertion', 'Quick', 'Merge', 
                      'Heap', 'Shell', 'Radix', 'Counting', 'Cocktail']
        
        self.algo_buttons = []
        button_width = 0.08
        start_x = 0.05
        
        for i, algo in enumerate(algorithms):
            row = i // 5
            col = i % 5
            ax_btn = self.fig.add_axes([start_x + col * 0.095, 0.02 - row * 0.035, 0.09, 0.03])
            btn = Button(ax_btn, algo, color='#34495E', hovercolor='#4D99FF')
            btn.on_clicked(lambda event, a=algo: self._on_algorithm_select(a))
            self.algo_buttons.append(btn)
    
    def _on_speed_change(self, val):
        """Handle speed slider change."""
        self.speed = int(val)
    
    def _on_size_change(self, val):
        """Handle array size change."""
        self.array_size = int(val)
        self._generate_new_array()
    
    def _on_start(self, event):
        """Handle start button click."""
        if not self.is_sorting:
            self._start_sorting()
    
    def _on_reset(self, event):
        """Handle reset button click."""
        self._reset()
    
    def _on_generate(self, event):
        """Handle generate new array button click."""
        self._generate_new_array()
    
    def _on_algorithm_select(self, algo_short: str):
        """Handle algorithm selection."""
        algo_map = {
            'Bubble': 'Bubble Sort',
            'Selection': 'Selection Sort',
            'Insertion': 'Insertion Sort',
            'Quick': 'Quick Sort',
            'Merge': 'Merge Sort',
            'Heap': 'Heap Sort',
            'Shell': 'Shell Sort',
            'Radix': 'Radix Sort',
            'Counting': 'Counting Sort',
            'Cocktail': 'Cocktail Shaker Sort'
        }
        self.current_algorithm = algo_map.get(algo_short, 'Bubble Sort')
        self.ax_bars.set_title(f'{self.current_algorithm}', fontsize=12)
        self._update_stats_display()
        self.fig.canvas.draw_idle()
    
    def _generate_new_array(self):
        """Generate a new random array."""
        self._reset()
        self.array = generate_array(self.array_size, self.array_type)
        self.original_array = self.array.copy()
        self._update_bars(self.array)
        self.ax_bars.set_xlim(-0.5, self.array_size - 0.5)
        self.ax_bars.set_ylim(0, max(self.array) * 1.1 if self.array else 100)
        self.fig.canvas.draw_idle()
    
    def _reset(self):
        """Reset the visualization."""
        if self.anim:
            self.anim.event_source.stop()
            self.anim = None
        
        self.is_sorting = False
        self.is_paused = False
        self.current_step = 0
        self.steps = []
        self.stats = None
        
        self.array = self.original_array.copy()
        self._update_bars(self.array)
        self._update_stats_display()
        self.fig.canvas.draw_idle()
    
    def _start_sorting(self):
        """Start the sorting visualization."""
        self.is_sorting = True
        
        # Run the sorting algorithm to get all steps
        result = run_sort(self.current_algorithm, self.array.copy())
        self.steps = result.steps
        self.stats = result.stats
        self.current_step = 0
        
        # Start animation
        self.anim = animation.FuncAnimation(
            self.fig,
            self._animate_step,
            frames=len(self.steps),
            interval=self.speed,
            repeat=False,
            blit=False
        )
        self.fig.canvas.draw_idle()
    
    def _animate_step(self, frame):
        """Animate a single step."""
        if frame >= len(self.steps):
            self.is_sorting = False
            return
        
        step = self.steps[frame]
        self._update_bars(step.array_state, step.index1, step.index2, step.action)
        self._update_stats_display(step.action, frame)
        
        # Update animation interval based on speed slider
        if self.anim:
            self.anim.event_source.interval = max(1, 201 - self.speed)
    
    def _update_bars(self, array: List[int], idx1: int = -1, idx2: int = -1, action: str = ""):
        """Update the bar visualization."""
        # Remove old bars and create new ones
        for bar in self.bars:
            bar.remove()
        
        colors = ['#4D99FF'] * len(array)
        
        # Color special indices
        if idx1 >= 0 and idx1 < len(colors):
            if action == 'compare':
                colors[idx1] = '#FFFF00'  # Yellow
            elif action == 'swap':
                colors[idx1] = '#FF0000'  # Red
            elif action == 'sorted':
                colors[idx1] = '#00FF00'  # Green
            elif action == 'pivot':
                colors[idx1] = '#8000FF'  # Purple
            elif action == 'merge':
                colors[idx1] = '#00BFFF'  # Cyan
        
        if idx2 >= 0 and idx2 < len(colors):
            if action == 'compare':
                colors[idx2] = '#FFFF00'  # Yellow
            elif action == 'swap':
                colors[idx2] = '#FF0000'  # Red
        
        if action == 'complete':
            colors = ['#00FF00'] * len(array)  # All green when complete
        
        self.bars = self.ax_bars.bar(
            range(len(array)), 
            array, 
            color=colors,
            edgecolor='white',
            linewidth=0.5
        )
    
    def _update_stats_display(self, action: str = "", frame: int = 0):
        """Update the statistics display."""
        self.ax_stats.clear()
        self.ax_stats.axis('off')
        
        info = get_algorithm_info(self.current_algorithm)
        
        text_lines = [
            f"Algorithm: {self.current_algorithm}",
            "",
            "Time Complexity:",
            f"  Best:    {info.get('time_best', 'N/A')}",
            f"  Average: {info.get('time_avg', 'N/A')}",
            f"  Worst:   {info.get('time_worst', 'N/A')}",
            "",
            f"Space Complexity: {info.get('space', 'N/A')}",
            "",
        ]
        
        if self.stats:
            text_lines.extend([
                "Statistics:",
                f"  Comparisons: {self.stats.comparisons}",
                f"  Swaps: {self.stats.swaps}",
                f"  Array Accesses: {self.stats.array_accesses}",
                f"  Time: {self.stats.time_ms:.3f} ms",
                "",
                f"Step: {frame + 1}/{len(self.steps)}" if self.steps else "",
                f"Action: {action}" if action else "",
            ])
        
        text_lines.extend([
            "",
            "Description:",
            info.get('description', 'N/A')[:60] + "..." if len(info.get('description', '')) > 60 else info.get('description', 'N/A'),
        ])
        
        y_pos = 0.95
        for line in text_lines:
            self.ax_stats.text(
                0.05, y_pos, line,
                transform=self.ax_stats.transAxes,
                fontsize=9,
                verticalalignment='top',
                fontfamily='monospace'
            )
            y_pos -= 0.055
    
    def run(self):
        """Run the visualizer."""
        plt.show()


class BattleVisualizer:
    """Visual battle mode - race multiple algorithms simultaneously with animated leaderboard."""
    
    def __init__(self, algorithms: List[str] = None, array_size: int = 50, 
                 array_type: ArrayType = ArrayType.RANDOM, rounds: int = 3):
        self.algorithms = algorithms or list(ALGORITHM_INFO.keys())
        self.array_size = array_size
        self.array_type = array_type
        self.rounds = rounds
        self.current_round = 0
        
        # Battle state
        self.scores = {algo: {'points': 0, 'wins': 0, 'total_time': 0.0, 
                              'comparisons': 0, 'swaps': 0} for algo in self.algorithms}
        self.round_results = []
        self.battle_complete = False
        
        # Visual elements
        self.fig = None
        self.ax_leaderboard = None
        self.ax_race = None
        self.ax_stats = None
        
        self._setup_figure()
    
    def _setup_figure(self):
        """Set up the battle visualization figure."""
        plt.style.use('dark_background')
        
        self.fig = plt.figure(figsize=(16, 10))
        self.fig.suptitle('⚔️ SORTING ALGORITHM BATTLE ⚔️', fontsize=18, fontweight='bold', color='#FFD700')
        
        # Leaderboard area (left side)
        self.ax_leaderboard = self.fig.add_axes([0.02, 0.15, 0.35, 0.75])
        self.ax_leaderboard.set_title('🏆 LEADERBOARD', fontsize=14, fontweight='bold', color='#FFD700')
        
        # Race progress area (right side)
        self.ax_race = self.fig.add_axes([0.42, 0.35, 0.55, 0.55])
        self.ax_race.set_title('🏁 Race Progress', fontsize=12, fontweight='bold')
        
        # Current round stats
        self.ax_stats = self.fig.add_axes([0.42, 0.08, 0.55, 0.22])
        self.ax_stats.set_title('📊 Round Statistics', fontsize=12, fontweight='bold')
        
        # Control buttons
        self._setup_controls()
        self._update_leaderboard_display()
    
    def _setup_controls(self):
        """Set up control buttons."""
        ax_start = self.fig.add_axes([0.05, 0.02, 0.12, 0.05])
        self.btn_start = Button(ax_start, '▶ Start Battle', color='#2ECC71', hovercolor='#27AE60')
        self.btn_start.on_clicked(self._on_start_battle)
        
        ax_next = self.fig.add_axes([0.19, 0.02, 0.12, 0.05])
        self.btn_next = Button(ax_next, '⏭ Next Round', color='#3498DB', hovercolor='#2980B9')
        self.btn_next.on_clicked(self._on_next_round)
    
    def _on_start_battle(self, event):
        """Start the battle."""
        self.current_round = 0
        self.scores = {algo: {'points': 0, 'wins': 0, 'total_time': 0.0, 
                              'comparisons': 0, 'swaps': 0} for algo in self.algorithms}
        self.round_results = []
        self.battle_complete = False
        self._run_round()
    
    def _on_next_round(self, event):
        """Run the next round."""
        if not self.battle_complete:
            self._run_round()
    
    def _run_round(self):
        """Run a single battle round."""
        if self.current_round >= self.rounds:
            self._show_final_results()
            return
        
        self.current_round += 1
        
        # Generate array for this round
        test_array = generate_array(self.array_size, self.array_type)
        
        # Update race display
        self.ax_race.clear()
        self.ax_race.set_title(f'🏁 Round {self.current_round}/{self.rounds}', fontsize=12, fontweight='bold')
        self.ax_race.set_xlim(0, 100)
        self.ax_race.set_ylim(-0.5, len(self.algorithms) - 0.5)
        self.ax_race.set_xlabel('Progress %')
        
        # Run all algorithms
        round_data = []
        
        for i, algo in enumerate(self.algorithms):
            arr_copy = test_array.copy()
            result = run_sort(algo, arr_copy)
            round_data.append((algo, result))
            
            # Update running totals
            self.scores[algo]['total_time'] += result.stats.time_ms
            self.scores[algo]['comparisons'] += result.stats.comparisons
            self.scores[algo]['swaps'] += result.stats.swaps
        
        # Sort by time
        round_data.sort(key=lambda x: x[1].stats.time_ms)
        
        # Assign points
        n = len(self.algorithms)
        for rank, (algo, result) in enumerate(round_data, 1):
            points = n - rank + 1
            self.scores[algo]['points'] += points
            if rank == 1:
                self.scores[algo]['wins'] += 1
        
        # Store round results
        self.round_results.append(round_data)
        
        # Visualize race (progress bars based on inverse time)
        max_time = max(r[1].stats.time_ms for r in round_data)
        colors = ['#FFD700', '#C0C0C0', '#CD7F32'] + ['#4D99FF'] * (len(self.algorithms) - 3)
        
        for i, (algo, result) in enumerate(round_data):
            # Progress bar (faster = longer bar)
            progress = 100 * (1 - (result.stats.time_ms / max_time)) if max_time > 0 else 100
            progress = max(10, min(100, progress + 20))  # Scale for visibility
            
            self.ax_race.barh(i, progress, color=colors[i], edgecolor='white', height=0.6)
            
            # Labels
            medal = "🥇" if i == 0 else "🥈" if i == 1 else "🥉" if i == 2 else f"#{i+1}"
            self.ax_race.text(-5, i, f"{medal} {algo}", ha='right', va='center', fontsize=9, color='white')
            self.ax_race.text(progress + 2, i, f"{result.stats.time_ms:.3f}ms", ha='left', va='center', fontsize=8)
        
        self.ax_race.set_yticks([])
        self.ax_race.invert_yaxis()
        
        # Update stats panel
        self._update_round_stats(round_data)
        
        # Update leaderboard
        self._update_leaderboard_display()
        
        self.fig.canvas.draw_idle()
    
    def _update_round_stats(self, round_data):
        """Update round statistics display."""
        self.ax_stats.clear()
        self.ax_stats.axis('off')
        self.ax_stats.set_title(f'📊 Round {self.current_round} Statistics', fontsize=12, fontweight='bold')
        
        winner = round_data[0]
        stats_text = (
            f"🏆 Round Winner: {winner[0]}\n"
            f"⏱️  Time: {winner[1].stats.time_ms:.4f} ms\n"
            f"🔍 Comparisons: {winner[1].stats.comparisons:,}\n"
            f"🔄 Swaps: {winner[1].stats.swaps:,}"
        )
        
        self.ax_stats.text(0.02, 0.9, stats_text, transform=self.ax_stats.transAxes,
                          fontsize=10, verticalalignment='top', fontfamily='monospace')
        
        # Round rankings in columns
        col2_text = "This Round:\n"
        for i, (algo, result) in enumerate(round_data[:5], 1):
            col2_text += f"  {i}. {algo[:15]}: {result.stats.time_ms:.3f}ms\n"
        
        self.ax_stats.text(0.4, 0.9, col2_text, transform=self.ax_stats.transAxes,
                          fontsize=9, verticalalignment='top', fontfamily='monospace')
    
    def _update_leaderboard_display(self):
        """Update the leaderboard visualization."""
        self.ax_leaderboard.clear()
        self.ax_leaderboard.axis('off')
        self.ax_leaderboard.set_title('🏆 LEADERBOARD', fontsize=14, fontweight='bold', color='#FFD700', pad=10)
        
        # Sort by points, then by time
        sorted_scores = sorted(self.scores.items(), 
                              key=lambda x: (-x[1]['points'], x[1]['total_time']))
        
        # Header
        header = f"{'Rank':<5}{'Algorithm':<18}{'Pts':<6}{'Wins':<6}"
        self.ax_leaderboard.text(0.02, 0.95, header, transform=self.ax_leaderboard.transAxes,
                                fontsize=10, fontweight='bold', fontfamily='monospace', color='#FFD700')
        
        self.ax_leaderboard.text(0.02, 0.92, "-"*40, transform=self.ax_leaderboard.transAxes,
                                fontsize=9, fontfamily='monospace', color='#666')
        
        # Scores
        y_pos = 0.88
        medals = ['🥇', '🥈', '🥉']
        colors = ['#FFD700', '#C0C0C0', '#CD7F32'] + ['#FFFFFF'] * 10
        
        for i, (algo, stats) in enumerate(sorted_scores):
            rank_str = medals[i] if i < 3 else f"#{i+1}"
            line = f"{rank_str:<4} {algo[:16]:<18}{stats['points']:<6}{stats['wins']:<6}"
            self.ax_leaderboard.text(0.02, y_pos, line, transform=self.ax_leaderboard.transAxes,
                                    fontsize=9, fontfamily='monospace', color=colors[i])
            y_pos -= 0.06
        
        # Round counter
        round_text = f"\nRound: {self.current_round}/{self.rounds}"
        self.ax_leaderboard.text(0.02, 0.08, round_text, transform=self.ax_leaderboard.transAxes,
                                fontsize=11, fontweight='bold', color='#00FF00')
    
    def _show_final_results(self):
        """Display final battle results."""
        self.battle_complete = True
        
        sorted_scores = sorted(self.scores.items(), 
                              key=lambda x: (-x[1]['points'], x[1]['total_time']))
        
        champion = sorted_scores[0]
        
        # Update race area with final results
        self.ax_race.clear()
        self.ax_race.axis('off')
        self.ax_race.set_title('🎊 BATTLE COMPLETE! 🎊', fontsize=16, fontweight='bold', color='#FFD700')
        
        result_text = (
            f"\n\n"
            f"          🏆 CHAMPION: {champion[0]} 🏆\n\n"
            f"          Total Points: {champion[1]['points']}\n"
            f"          Round Wins: {champion[1]['wins']}/{self.rounds}\n"
            f"          Average Time: {champion[1]['total_time']/self.rounds:.4f} ms\n\n"
        )
        
        if len(sorted_scores) > 1:
            runner = sorted_scores[1]
            result_text += f"          🥈 Runner-up: {runner[0]} ({runner[1]['points']} pts)\n"
        
        if len(sorted_scores) > 2:
            third = sorted_scores[2]
            result_text += f"          🥉 Third: {third[0]} ({third[1]['points']} pts)\n"
        
        self.ax_race.text(0.1, 0.9, result_text, transform=self.ax_race.transAxes,
                         fontsize=12, verticalalignment='top', fontfamily='monospace',
                         color='#FFFFFF', bbox=dict(boxstyle='round', facecolor='#1a1a2e', edgecolor='#FFD700'))
        
        # Update stats with overall performance
        self.ax_stats.clear()
        self.ax_stats.axis('off')
        self.ax_stats.set_title('📊 Final Statistics', fontsize=12, fontweight='bold')
        
        # Find bests
        fastest = min(self.scores.items(), key=lambda x: x[1]['total_time'])
        least_comp = min(self.scores.items(), key=lambda x: x[1]['comparisons'])
        least_swaps = min(self.scores.items(), key=lambda x: x[1]['swaps'])
        
        final_stats = (
            f"⚡ Fastest: {fastest[0]} ({fastest[1]['total_time']/self.rounds:.4f} ms avg)\n"
            f"🔍 Least Comparisons: {least_comp[0]} ({least_comp[1]['comparisons']:,} total)\n"
            f"🔄 Least Swaps: {least_swaps[0]} ({least_swaps[1]['swaps']:,} total)"
        )
        
        self.ax_stats.text(0.02, 0.8, final_stats, transform=self.ax_stats.transAxes,
                          fontsize=10, verticalalignment='top', fontfamily='monospace')
        
        self._update_leaderboard_display()
        self.fig.canvas.draw_idle()
    
    def run(self):
        """Run the battle visualizer."""
        plt.show()


class Visualizer:
    """Legacy Visualizer class for backward compatibility."""
    
    def __init__(self, sorting_algorithm=None):
        self.sorting_algorithm = sorting_algorithm
        self._visualizer = None
        self.is_rendered = False
        self.is_running = False

    def visualize(self, array):
        """Visualization logic."""
        self._visualizer = SortingVisualizer(array_size=len(array))
        self._visualizer.array = array
        self._visualizer.original_array = array.copy()
        self._visualizer._update_bars(array)

    def update_display(self, array):
        """Update the display with the current state of the array."""
        if self._visualizer:
            self._visualizer._update_bars(array)

    def render(self, array):
        """Render the array."""
        self.visualize(array)
        self.is_rendered = True

    def handle_user_input(self, action):
        """Handle user input."""
        if action == 'start':
            self.is_running = True

    def reset(self):
        """Reset the visualizer."""
        if self._visualizer:
            self._visualizer._reset()
        self.is_rendered = False
        self.is_running = False

    def run(self, array=None):
        """Run the sorting algorithm and visualize the process."""
        if array is None:
            array = generate_array(50)
        
        self._visualizer = SortingVisualizer(array_size=len(array))
        self._visualizer.array = array
        self._visualizer.original_array = array.copy()
        self._visualizer.run()