/**
 * Sorting Visualizer - JavaScript Application
 * 
 * This application provides a visual demonstration of various sorting algorithms
 * with real-time animation, statistics tracking, and audio feedback.
 */

// ============================================
// ALGORITHM INFORMATION
// ============================================

const ALGORITHM_INFO = {
    'Bubble Sort': {
        time_best: 'O(n)',
        time_avg: 'O(n²)',
        time_worst: 'O(n²)',
        space: 'O(1)',
        description: 'Repeatedly swaps adjacent elements if they are in wrong order. Simple but inefficient for large datasets.',
        stable: true
    },
    'Selection Sort': {
        time_best: 'O(n²)',
        time_avg: 'O(n²)',
        time_worst: 'O(n²)',
        space: 'O(1)',
        description: 'Finds the minimum element and places it at the beginning. Always performs O(n²) comparisons.',
        stable: false
    },
    'Insertion Sort': {
        time_best: 'O(n)',
        time_avg: 'O(n²)',
        time_worst: 'O(n²)',
        space: 'O(1)',
        description: 'Builds sorted array one element at a time by inserting each element in its correct position.',
        stable: true
    },
    'Quick Sort': {
        time_best: 'O(n log n)',
        time_avg: 'O(n log n)',
        time_worst: 'O(n²)',
        space: 'O(log n)',
        description: 'Divide-and-conquer algorithm that picks a pivot and partitions the array. Very efficient in practice.',
        stable: false
    },
    'Merge Sort': {
        time_best: 'O(n log n)',
        time_avg: 'O(n log n)',
        time_worst: 'O(n log n)',
        space: 'O(n)',
        description: 'Divide-and-conquer that divides array, sorts halves, and merges. Guaranteed O(n log n) performance.',
        stable: true
    },
    'Heap Sort': {
        time_best: 'O(n log n)',
        time_avg: 'O(n log n)',
        time_worst: 'O(n log n)',
        space: 'O(1)',
        description: 'Uses a binary heap data structure to sort elements. In-place with guaranteed O(n log n).',
        stable: false
    },
    'Shell Sort': {
        time_best: 'O(n log n)',
        time_avg: 'O(n^1.5)',
        time_worst: 'O(n²)',
        space: 'O(1)',
        description: 'Generalization of insertion sort using gap sequences. Faster than simple O(n²) algorithms.',
        stable: false
    },
    'Radix Sort': {
        time_best: 'O(nk)',
        time_avg: 'O(nk)',
        time_worst: 'O(nk)',
        space: 'O(n + k)',
        description: 'Non-comparative sort that groups elements by individual digits. Very fast for integers.',
        stable: true
    },
    'Counting Sort': {
        time_best: 'O(n + k)',
        time_avg: 'O(n + k)',
        time_worst: 'O(n + k)',
        space: 'O(k)',
        description: 'Non-comparative sort that counts occurrences. Efficient when range is not much larger than n.',
        stable: true
    },
    'Cocktail Shaker Sort': {
        time_best: 'O(n)',
        time_avg: 'O(n²)',
        time_worst: 'O(n²)',
        space: 'O(1)',
        description: 'Bidirectional bubble sort that traverses in both directions. Slightly better than bubble sort.',
        stable: true
    }
};

// ============================================
// COLOR CONSTANTS
// ============================================

const COLORS = {
    default: '#4D99FF',
    compare: '#FFFF00',
    swap: '#FF4444',
    sorted: '#00FF00',
    pivot: '#8000FF',
    merge: '#00BFFF'
};

// ============================================
// GLOBAL STATE
// ============================================

let array = [];
let arraySize = 50;
let speed = 50;
let isSorting = false;
let isPaused = false;
let currentAlgorithm = 'Bubble Sort';
let steps = [];
let currentStep = 0;
let stats = { comparisons: 0, swaps: 0, array_accesses: 0, time_ms: 0 };
let animationId = null;
let audioContext = null;
let enableSound = false;

// DOM Elements
let canvas, ctx;

// ============================================
// INITIALIZATION
// ============================================

document.addEventListener('DOMContentLoaded', () => {
    // Get canvas and context
    canvas = document.getElementById('sortingCanvas');
    ctx = canvas.getContext('2d');
    
    // Set canvas size
    resizeCanvas();
    window.addEventListener('resize', resizeCanvas);
    
    // Initialize audio context
    try {
        audioContext = new (window.AudioContext || window.webkitAudioContext)();
    } catch (e) {
        console.log('Audio not supported');
    }
    
    // Set up event listeners
    setupEventListeners();
    
    // Generate initial array
    generateArray();
    
    // Update algorithm info
    updateAlgorithmInfo();
});

function resizeCanvas() {
    const container = canvas.parentElement;
    canvas.width = container.clientWidth - 40;
    canvas.height = 400;
    if (array.length > 0) {
        drawArray(array);
    }
}

function setupEventListeners() {
    // Algorithm select
    document.getElementById('algorithmSelect').addEventListener('change', (e) => {
        currentAlgorithm = e.target.value;
        updateAlgorithmInfo();
    });
    
    // Array size slider
    document.getElementById('arraySize').addEventListener('input', (e) => {
        arraySize = parseInt(e.target.value);
        document.getElementById('sizeValue').textContent = arraySize;
        if (!isSorting) {
            generateArray();
        }
    });
    
    // Speed slider
    document.getElementById('speed').addEventListener('input', (e) => {
        speed = parseInt(e.target.value);
        document.getElementById('speedValue').textContent = speed;
    });
    
    // Array type select
    document.getElementById('arrayType').addEventListener('change', (e) => {
        if (!isSorting) {
            generateArray();
        }
    });
    
    // Buttons
    document.getElementById('generateArray').addEventListener('click', () => {
        if (!isSorting) {
            generateArray();
        }
    });
    
    document.getElementById('startSorting').addEventListener('click', startSorting);
    document.getElementById('pauseSorting').addEventListener('click', togglePause);
    document.getElementById('resetArray').addEventListener('click', resetArray);
    
    // Sound checkbox
    document.getElementById('enableSound').addEventListener('change', (e) => {
        enableSound = e.target.checked;
        if (enableSound && audioContext && audioContext.state === 'suspended') {
            audioContext.resume();
        }
    });
}

// ============================================
// ARRAY GENERATION
// ============================================

function generateArray() {
    const arrayType = document.getElementById('arrayType').value;
    
    switch (arrayType) {
        case 'random':
            array = generateRandomArray(arraySize);
            break;
        case 'nearly_sorted':
            array = generateNearlySortedArray(arraySize);
            break;
        case 'reversed':
            array = generateReversedArray(arraySize);
            break;
        case 'sorted':
            array = generateSortedArray(arraySize);
            break;
        case 'few_unique':
            array = generateFewUniqueArray(arraySize);
            break;
        default:
            array = generateRandomArray(arraySize);
    }
    
    drawArray(array);
    resetStats();
}

function generateRandomArray(size) {
    const arr = [];
    for (let i = 0; i < size; i++) {
        arr.push(Math.floor(Math.random() * 100) + 1);
    }
    return arr;
}

function generateNearlySortedArray(size) {
    const arr = [];
    for (let i = 0; i < size; i++) {
        arr.push(i + 1);
    }
    // Perform a few random swaps
    for (let i = 0; i < Math.floor(size / 10); i++) {
        const idx1 = Math.floor(Math.random() * size);
        const idx2 = Math.floor(Math.random() * size);
        [arr[idx1], arr[idx2]] = [arr[idx2], arr[idx1]];
    }
    return arr;
}

function generateReversedArray(size) {
    const arr = [];
    for (let i = size; i > 0; i--) {
        arr.push(i);
    }
    return arr;
}

function generateSortedArray(size) {
    const arr = [];
    for (let i = 1; i <= size; i++) {
        arr.push(i);
    }
    return arr;
}

function generateFewUniqueArray(size) {
    const uniqueValues = [10, 30, 50, 70, 90];
    const arr = [];
    for (let i = 0; i < size; i++) {
        arr.push(uniqueValues[Math.floor(Math.random() * uniqueValues.length)]);
    }
    return arr;
}

// ============================================
// SORTING ALGORITHMS (Pure JavaScript)
// ============================================

function bubbleSort(arr) {
    const steps = [];
    const result = { comparisons: 0, swaps: 0, array_accesses: 0 };
    arr = [...arr];
    
    steps.push({ array_state: [...arr], index1: -1, index2: -1, action: 'initial' });
    
    const n = arr.length;
    for (let i = 0; i < n - 1; i++) {
        let swapped = false;
        for (let j = 0; j < n - i - 1; j++) {
            result.comparisons++;
            result.array_accesses += 2;
            steps.push({ array_state: [...arr], index1: j, index2: j + 1, action: 'compare' });
            
            if (arr[j] > arr[j + 1]) {
                [arr[j], arr[j + 1]] = [arr[j + 1], arr[j]];
                result.swaps++;
                result.array_accesses += 4;
                steps.push({ array_state: [...arr], index1: j, index2: j + 1, action: 'swap' });
                swapped = true;
            }
        }
        steps.push({ array_state: [...arr], index1: n - i - 1, index2: -1, action: 'sorted' });
        if (!swapped) break;
    }
    
    steps.push({ array_state: [...arr], index1: -1, index2: -1, action: 'complete' });
    return { steps, stats: result, sorted_array: arr };
}

function selectionSort(arr) {
    const steps = [];
    const result = { comparisons: 0, swaps: 0, array_accesses: 0 };
    arr = [...arr];
    
    steps.push({ array_state: [...arr], index1: -1, index2: -1, action: 'initial' });
    
    const n = arr.length;
    for (let i = 0; i < n - 1; i++) {
        let minIdx = i;
        for (let j = i + 1; j < n; j++) {
            result.comparisons++;
            result.array_accesses += 2;
            steps.push({ array_state: [...arr], index1: minIdx, index2: j, action: 'compare' });
            
            if (arr[j] < arr[minIdx]) {
                minIdx = j;
            }
        }
        if (minIdx !== i) {
            [arr[i], arr[minIdx]] = [arr[minIdx], arr[i]];
            result.swaps++;
            result.array_accesses += 4;
            steps.push({ array_state: [...arr], index1: i, index2: minIdx, action: 'swap' });
        }
        steps.push({ array_state: [...arr], index1: i, index2: -1, action: 'sorted' });
    }
    
    steps.push({ array_state: [...arr], index1: -1, index2: -1, action: 'complete' });
    return { steps, stats: result, sorted_array: arr };
}

function insertionSort(arr) {
    const steps = [];
    const result = { comparisons: 0, swaps: 0, array_accesses: 0 };
    arr = [...arr];
    
    steps.push({ array_state: [...arr], index1: -1, index2: -1, action: 'initial' });
    
    const n = arr.length;
    for (let i = 1; i < n; i++) {
        const key = arr[i];
        result.array_accesses++;
        steps.push({ array_state: [...arr], index1: i, index2: -1, action: 'pivot' });
        
        let j = i - 1;
        while (j >= 0 && arr[j] > key) {
            result.comparisons++;
            result.array_accesses += 2;
            steps.push({ array_state: [...arr], index1: j, index2: j + 1, action: 'compare' });
            
            arr[j + 1] = arr[j];
            result.swaps++;
            result.array_accesses += 2;
            steps.push({ array_state: [...arr], index1: j, index2: j + 1, action: 'swap' });
            j--;
        }
        if (j >= 0) {
            result.comparisons++;
            result.array_accesses++;
        }
        arr[j + 1] = key;
        result.array_accesses++;
        steps.push({ array_state: [...arr], index1: j + 1, index2: -1, action: 'sorted' });
    }
    
    steps.push({ array_state: [...arr], index1: -1, index2: -1, action: 'complete' });
    return { steps, stats: result, sorted_array: arr };
}

function quickSort(arr) {
    const steps = [];
    const result = { comparisons: 0, swaps: 0, array_accesses: 0 };
    arr = [...arr];
    
    steps.push({ array_state: [...arr], index1: -1, index2: -1, action: 'initial' });
    
    function partition(low, high) {
        const pivot = arr[high];
        result.array_accesses++;
        steps.push({ array_state: [...arr], index1: high, index2: -1, action: 'pivot' });
        
        let i = low - 1;
        for (let j = low; j < high; j++) {
            result.comparisons++;
            result.array_accesses++;
            steps.push({ array_state: [...arr], index1: j, index2: high, action: 'compare' });
            
            if (arr[j] < pivot) {
                i++;
                if (i !== j) {
                    [arr[i], arr[j]] = [arr[j], arr[i]];
                    result.swaps++;
                    result.array_accesses += 4;
                    steps.push({ array_state: [...arr], index1: i, index2: j, action: 'swap' });
                }
            }
        }
        if (i + 1 !== high) {
            [arr[i + 1], arr[high]] = [arr[high], arr[i + 1]];
            result.swaps++;
            result.array_accesses += 4;
            steps.push({ array_state: [...arr], index1: i + 1, index2: high, action: 'swap' });
        }
        steps.push({ array_state: [...arr], index1: i + 1, index2: -1, action: 'sorted' });
        return i + 1;
    }
    
    function quickSortRecursive(low, high) {
        if (low < high) {
            const pi = partition(low, high);
            quickSortRecursive(low, pi - 1);
            quickSortRecursive(pi + 1, high);
        }
    }
    
    if (arr.length > 0) {
        quickSortRecursive(0, arr.length - 1);
    }
    
    steps.push({ array_state: [...arr], index1: -1, index2: -1, action: 'complete' });
    return { steps, stats: result, sorted_array: arr };
}

function mergeSort(arr) {
    const steps = [];
    const result = { comparisons: 0, swaps: 0, array_accesses: 0 };
    arr = [...arr];
    
    steps.push({ array_state: [...arr], index1: -1, index2: -1, action: 'initial' });
    
    function merge(left, mid, right) {
        const L = arr.slice(left, mid + 1);
        const R = arr.slice(mid + 1, right + 1);
        result.array_accesses += (mid - left + 1) + (right - mid);
        
        let i = 0, j = 0, k = left;
        
        while (i < L.length && j < R.length) {
            result.comparisons++;
            steps.push({ array_state: [...arr], index1: left + i, index2: mid + 1 + j, action: 'compare' });
            
            if (L[i] <= R[j]) {
                arr[k] = L[i];
                i++;
            } else {
                arr[k] = R[j];
                j++;
            }
            result.array_accesses++;
            steps.push({ array_state: [...arr], index1: k, index2: -1, action: 'merge' });
            k++;
        }
        
        while (i < L.length) {
            arr[k] = L[i];
            result.array_accesses++;
            steps.push({ array_state: [...arr], index1: k, index2: -1, action: 'merge' });
            i++;
            k++;
        }
        
        while (j < R.length) {
            arr[k] = R[j];
            result.array_accesses++;
            steps.push({ array_state: [...arr], index1: k, index2: -1, action: 'merge' });
            j++;
            k++;
        }
    }
    
    function mergeSortRecursive(left, right) {
        if (left < right) {
            const mid = Math.floor((left + right) / 2);
            mergeSortRecursive(left, mid);
            mergeSortRecursive(mid + 1, right);
            merge(left, mid, right);
        }
    }
    
    if (arr.length > 0) {
        mergeSortRecursive(0, arr.length - 1);
    }
    
    steps.push({ array_state: [...arr], index1: -1, index2: -1, action: 'complete' });
    return { steps, stats: result, sorted_array: arr };
}

function heapSort(arr) {
    const steps = [];
    const result = { comparisons: 0, swaps: 0, array_accesses: 0 };
    arr = [...arr];
    
    steps.push({ array_state: [...arr], index1: -1, index2: -1, action: 'initial' });
    
    function heapify(n, i) {
        let largest = i;
        const left = 2 * i + 1;
        const right = 2 * i + 2;
        
        if (left < n) {
            result.comparisons++;
            result.array_accesses += 2;
            steps.push({ array_state: [...arr], index1: left, index2: largest, action: 'compare' });
            if (arr[left] > arr[largest]) {
                largest = left;
            }
        }
        
        if (right < n) {
            result.comparisons++;
            result.array_accesses += 2;
            steps.push({ array_state: [...arr], index1: right, index2: largest, action: 'compare' });
            if (arr[right] > arr[largest]) {
                largest = right;
            }
        }
        
        if (largest !== i) {
            [arr[i], arr[largest]] = [arr[largest], arr[i]];
            result.swaps++;
            result.array_accesses += 4;
            steps.push({ array_state: [...arr], index1: i, index2: largest, action: 'swap' });
            heapify(n, largest);
        }
    }
    
    const n = arr.length;
    
    // Build max heap
    for (let i = Math.floor(n / 2) - 1; i >= 0; i--) {
        heapify(n, i);
    }
    
    // Extract elements
    for (let i = n - 1; i > 0; i--) {
        [arr[0], arr[i]] = [arr[i], arr[0]];
        result.swaps++;
        result.array_accesses += 4;
        steps.push({ array_state: [...arr], index1: 0, index2: i, action: 'swap' });
        steps.push({ array_state: [...arr], index1: i, index2: -1, action: 'sorted' });
        heapify(i, 0);
    }
    
    steps.push({ array_state: [...arr], index1: -1, index2: -1, action: 'complete' });
    return { steps, stats: result, sorted_array: arr };
}

function shellSort(arr) {
    const steps = [];
    const result = { comparisons: 0, swaps: 0, array_accesses: 0 };
    arr = [...arr];
    
    steps.push({ array_state: [...arr], index1: -1, index2: -1, action: 'initial' });
    
    const n = arr.length;
    for (let gap = Math.floor(n / 2); gap > 0; gap = Math.floor(gap / 2)) {
        for (let i = gap; i < n; i++) {
            const temp = arr[i];
            result.array_accesses++;
            let j = i;
            
            while (j >= gap) {
                result.comparisons++;
                result.array_accesses++;
                steps.push({ array_state: [...arr], index1: j, index2: j - gap, action: 'compare' });
                
                if (arr[j - gap] > temp) {
                    arr[j] = arr[j - gap];
                    result.swaps++;
                    result.array_accesses += 2;
                    steps.push({ array_state: [...arr], index1: j, index2: j - gap, action: 'swap' });
                    j -= gap;
                } else {
                    break;
                }
            }
            arr[j] = temp;
            result.array_accesses++;
        }
    }
    
    steps.push({ array_state: [...arr], index1: -1, index2: -1, action: 'complete' });
    return { steps, stats: result, sorted_array: arr };
}

function radixSort(arr) {
    const steps = [];
    const result = { comparisons: 0, swaps: 0, array_accesses: 0 };
    arr = [...arr];
    
    if (arr.length === 0) {
        return { steps, stats: result, sorted_array: arr };
    }
    
    steps.push({ array_state: [...arr], index1: -1, index2: -1, action: 'initial' });
    
    const maxVal = Math.max(...arr);
    result.array_accesses += arr.length;
    
    for (let exp = 1; Math.floor(maxVal / exp) > 0; exp *= 10) {
        const output = new Array(arr.length).fill(0);
        const count = new Array(10).fill(0);
        
        for (let i = 0; i < arr.length; i++) {
            const digit = Math.floor(arr[i] / exp) % 10;
            count[digit]++;
            result.array_accesses++;
            steps.push({ array_state: [...arr], index1: i, index2: -1, action: 'compare' });
        }
        
        for (let i = 1; i < 10; i++) {
            count[i] += count[i - 1];
        }
        
        for (let i = arr.length - 1; i >= 0; i--) {
            const digit = Math.floor(arr[i] / exp) % 10;
            output[count[digit] - 1] = arr[i];
            count[digit]--;
            result.array_accesses += 2;
        }
        
        arr = [...output];
        result.swaps += arr.length;
        steps.push({ array_state: [...arr], index1: -1, index2: -1, action: 'merge' });
    }
    
    steps.push({ array_state: [...arr], index1: -1, index2: -1, action: 'complete' });
    return { steps, stats: result, sorted_array: arr };
}

function countingSort(arr) {
    const steps = [];
    const result = { comparisons: 0, swaps: 0, array_accesses: 0 };
    arr = [...arr];
    
    if (arr.length === 0) {
        return { steps, stats: result, sorted_array: arr };
    }
    
    steps.push({ array_state: [...arr], index1: -1, index2: -1, action: 'initial' });
    
    const maxVal = Math.max(...arr);
    const minVal = Math.min(...arr);
    result.array_accesses += 2 * arr.length;
    
    const range = maxVal - minVal + 1;
    const count = new Array(range).fill(0);
    const output = new Array(arr.length).fill(0);
    
    for (let i = 0; i < arr.length; i++) {
        count[arr[i] - minVal]++;
        result.array_accesses++;
        steps.push({ array_state: [...arr], index1: i, index2: -1, action: 'compare' });
    }
    
    for (let i = 1; i < range; i++) {
        count[i] += count[i - 1];
    }
    
    for (let i = arr.length - 1; i >= 0; i--) {
        output[count[arr[i] - minVal] - 1] = arr[i];
        count[arr[i] - minVal]--;
        result.array_accesses += 2;
    }
    
    arr = [...output];
    result.swaps = arr.length;
    
    steps.push({ array_state: [...arr], index1: -1, index2: -1, action: 'complete' });
    return { steps, stats: result, sorted_array: arr };
}

function cocktailSort(arr) {
    const steps = [];
    const result = { comparisons: 0, swaps: 0, array_accesses: 0 };
    arr = [...arr];
    
    steps.push({ array_state: [...arr], index1: -1, index2: -1, action: 'initial' });
    
    let swapped = true;
    let start = 0;
    let end = arr.length - 1;
    
    while (swapped) {
        swapped = false;
        
        // Forward pass
        for (let i = start; i < end; i++) {
            result.comparisons++;
            result.array_accesses += 2;
            steps.push({ array_state: [...arr], index1: i, index2: i + 1, action: 'compare' });
            
            if (arr[i] > arr[i + 1]) {
                [arr[i], arr[i + 1]] = [arr[i + 1], arr[i]];
                result.swaps++;
                result.array_accesses += 4;
                steps.push({ array_state: [...arr], index1: i, index2: i + 1, action: 'swap' });
                swapped = true;
            }
        }
        
        if (!swapped) break;
        
        steps.push({ array_state: [...arr], index1: end, index2: -1, action: 'sorted' });
        end--;
        swapped = false;
        
        // Backward pass
        for (let i = end - 1; i >= start; i--) {
            result.comparisons++;
            result.array_accesses += 2;
            steps.push({ array_state: [...arr], index1: i, index2: i + 1, action: 'compare' });
            
            if (arr[i] > arr[i + 1]) {
                [arr[i], arr[i + 1]] = [arr[i + 1], arr[i]];
                result.swaps++;
                result.array_accesses += 4;
                steps.push({ array_state: [...arr], index1: i, index2: i + 1, action: 'swap' });
                swapped = true;
            }
        }
        
        steps.push({ array_state: [...arr], index1: start, index2: -1, action: 'sorted' });
        start++;
    }
    
    steps.push({ array_state: [...arr], index1: -1, index2: -1, action: 'complete' });
    return { steps, stats: result, sorted_array: arr };
}

// Map algorithm names to functions
const SORT_FUNCTIONS = {
    'Bubble Sort': bubbleSort,
    'Selection Sort': selectionSort,
    'Insertion Sort': insertionSort,
    'Quick Sort': quickSort,
    'Merge Sort': mergeSort,
    'Heap Sort': heapSort,
    'Shell Sort': shellSort,
    'Radix Sort': radixSort,
    'Counting Sort': countingSort,
    'Cocktail Shaker Sort': cocktailSort
};

// ============================================
// VISUALIZATION
// ============================================

function drawArray(arr, idx1 = -1, idx2 = -1, action = '') {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    
    const barWidth = (canvas.width - 20) / arr.length;
    const maxVal = Math.max(...arr, 1);
    const heightScale = (canvas.height - 40) / maxVal;
    
    for (let i = 0; i < arr.length; i++) {
        let color = COLORS.default;
        
        if (action === 'complete') {
            color = COLORS.sorted;
        } else if (i === idx1 || i === idx2) {
            switch (action) {
                case 'compare':
                    color = COLORS.compare;
                    break;
                case 'swap':
                    color = COLORS.swap;
                    break;
                case 'sorted':
                    color = COLORS.sorted;
                    break;
                case 'pivot':
                    color = COLORS.pivot;
                    break;
                case 'merge':
                    color = COLORS.merge;
                    break;
            }
        }
        
        const barHeight = arr[i] * heightScale;
        const x = 10 + i * barWidth;
        const y = canvas.height - 20 - barHeight;
        
        // Draw bar
        ctx.fillStyle = color;
        ctx.fillRect(x, y, barWidth - 1, barHeight);
        
        // Draw border
        ctx.strokeStyle = 'rgba(255, 255, 255, 0.3)';
        ctx.strokeRect(x, y, barWidth - 1, barHeight);
    }
}

// ============================================
// SOUND
// ============================================

function playSound(value, maxValue) {
    if (!enableSound || !audioContext) return;
    
    const oscillator = audioContext.createOscillator();
    const gainNode = audioContext.createGain();
    
    oscillator.connect(gainNode);
    gainNode.connect(audioContext.destination);
    
    // Map value to frequency (200Hz - 800Hz)
    const frequency = 200 + (value / maxValue) * 600;
    oscillator.frequency.value = frequency;
    oscillator.type = 'sine';
    
    gainNode.gain.setValueAtTime(0.1, audioContext.currentTime);
    gainNode.gain.exponentialRampToValueAtTime(0.01, audioContext.currentTime + 0.1);
    
    oscillator.start(audioContext.currentTime);
    oscillator.stop(audioContext.currentTime + 0.1);
}

// ============================================
// SORTING CONTROL
// ============================================

function startSorting() {
    if (isSorting) return;
    
    isSorting = true;
    isPaused = false;
    
    // Update button states
    document.getElementById('startSorting').disabled = true;
    document.getElementById('pauseSorting').disabled = false;
    document.getElementById('generateArray').disabled = true;
    document.getElementById('resetArray').disabled = true;
    
    // Get sorting function and run it
    const sortFunc = SORT_FUNCTIONS[currentAlgorithm];
    const startTime = performance.now();
    const result = sortFunc([...array]);
    const endTime = performance.now();
    
    steps = result.steps;
    stats = result.stats;
    stats.time_ms = endTime - startTime;
    currentStep = 0;
    
    // Start animation
    animateSteps();
}

function animateSteps() {
    if (currentStep >= steps.length) {
        finishSorting();
        return;
    }
    
    if (isPaused) {
        return;
    }
    
    const step = steps[currentStep];
    drawArray(step.array_state, step.index1, step.index2, step.action);
    
    // Play sound for comparisons and swaps
    if (step.index1 >= 0 && step.array_state[step.index1]) {
        playSound(step.array_state[step.index1], Math.max(...step.array_state));
    }
    
    // Update step indicator
    document.getElementById('currentStep').textContent = `Step: ${currentStep + 1}/${steps.length}`;
    document.getElementById('currentAction').textContent = `Action: ${step.action}`;
    
    // Update stats
    updateStatsDisplay();
    
    currentStep++;
    
    // Schedule next step
    animationId = setTimeout(animateSteps, Math.max(1, 501 - speed));
}

function togglePause() {
    isPaused = !isPaused;
    document.getElementById('pauseSorting').textContent = isPaused ? '▶️ Resume' : '⏸️ Pause';
    
    if (!isPaused) {
        animateSteps();
    }
}

function finishSorting() {
    isSorting = false;
    isPaused = false;
    
    // Update button states
    document.getElementById('startSorting').disabled = false;
    document.getElementById('pauseSorting').disabled = true;
    document.getElementById('pauseSorting').textContent = '⏸️ Pause';
    document.getElementById('generateArray').disabled = false;
    document.getElementById('resetArray').disabled = false;
    
    // Final update
    if (steps.length > 0) {
        const finalStep = steps[steps.length - 1];
        array = [...finalStep.array_state];
        drawArray(array, -1, -1, 'complete');
    }
    
    updateStatsDisplay();
}

function resetArray() {
    if (animationId) {
        clearTimeout(animationId);
        animationId = null;
    }
    
    isSorting = false;
    isPaused = false;
    currentStep = 0;
    steps = [];
    
    // Update button states
    document.getElementById('startSorting').disabled = false;
    document.getElementById('pauseSorting').disabled = true;
    document.getElementById('pauseSorting').textContent = '⏸️ Pause';
    document.getElementById('generateArray').disabled = false;
    document.getElementById('resetArray').disabled = false;
    
    generateArray();
}

// ============================================
// UI UPDATES
// ============================================

function updateAlgorithmInfo() {
    const info = ALGORITHM_INFO[currentAlgorithm];
    
    document.getElementById('statAlgorithm').textContent = currentAlgorithm;
    document.getElementById('complexityBest').textContent = info.time_best;
    document.getElementById('complexityAvg').textContent = info.time_avg;
    document.getElementById('complexityWorst').textContent = info.time_worst;
    document.getElementById('complexitySpace').textContent = info.space;
    document.getElementById('algorithmDescription').textContent = info.description;
}

function updateStatsDisplay() {
    document.getElementById('statComparisons').textContent = stats.comparisons.toLocaleString();
    document.getElementById('statSwaps').textContent = stats.swaps.toLocaleString();
    document.getElementById('statAccesses').textContent = stats.array_accesses.toLocaleString();
    document.getElementById('statTime').textContent = `${stats.time_ms.toFixed(2)} ms`;
}

function resetStats() {
    stats = { comparisons: 0, swaps: 0, array_accesses: 0, time_ms: 0 };
    updateStatsDisplay();
    document.getElementById('currentStep').textContent = 'Step: 0';
    document.getElementById('currentAction').textContent = 'Action: -';
}