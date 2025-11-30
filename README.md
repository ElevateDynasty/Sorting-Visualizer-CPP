# 🎯 Sorting Algorithm Visualizer

<div align="center">

![Sorting Visualizer](https://img.shields.io/badge/DSA-Sorting%20Visualizer-blue?style=for-the-badge)
![C++](https://img.shields.io/badge/C++-17-00599C?style=for-the-badge&logo=cplusplus)
![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**A comprehensive visualization tool for sorting algorithms with C++ core, Python GUI, and Web interface**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Battle Mode](#-battle-mode) • [Contributing](#-contributing)

</div>

---

## ✨ Features

### 🔢 10 Sorting Algorithms
| Algorithm | Time (Best) | Time (Avg) | Time (Worst) | Space |
|-----------|-------------|------------|--------------|-------|
| Bubble Sort | O(n) | O(n²) | O(n²) | O(1) |
| Selection Sort | O(n²) | O(n²) | O(n²) | O(1) |
| Insertion Sort | O(n) | O(n²) | O(n²) | O(1) |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) |
| Heap Sort | O(n log n) | O(n log n) | O(n log n) | O(1) |
| Shell Sort | O(n log n) | O(n^1.3) | O(n²) | O(1) |
| Radix Sort | O(nk) | O(nk) | O(nk) | O(n+k) |
| Counting Sort | O(n+k) | O(n+k) | O(n+k) | O(k) |
| Cocktail Shaker Sort | O(n) | O(n²) | O(n²) | O(1) |

### 🎨 Multiple Visualization Modes
- **🖥️ Python GUI** - Real-time matplotlib animation with controls
- **📊 CLI Mode** - Text-based output with statistics
- **🌐 Web Interface** - Browser-based visualization with HTML5 Canvas
- **⚔️ Battle Mode** - Race algorithms against each other with leaderboard!

### 📈 Statistics Tracking
- Comparisons count
- Swaps count
- Array accesses
- Execution time
- Step-by-step visualization

---

## 📁 Project Structure

```
sorting-visualizer/
├── 📂 src/
│   ├── 📂 core/                    # C++ Core
│   │   ├── 📂 algorithms/          # Sorting implementations
│   │   │   ├── sorting.hpp         # Header with all declarations
│   │   │   ├── bubble_sort.cpp     # Bubble, Selection, Insertion, Cocktail, Shell
│   │   │   ├── quick_sort.cpp      # Quick Sort with step tracking
│   │   │   ├── merge_sort.cpp      # Merge Sort with step tracking
│   │   │   └── heap_sort.cpp       # Heap, Radix, Counting Sort
│   │   ├── 📂 bindings/            # Python bindings (pybind11)
│   │   └── CMakeLists.txt
│   ├── 📂 visualization/           # Python Visualizer
│   │   ├── main.py                 # CLI entry point
│   │   ├── visualizer.py           # Matplotlib GUI & Battle mode
│   │   └── utils.py                # Utilities & helpers
│   └── 📂 wasm/                    # WebAssembly bindings
├── 📂 web/                         # Web Interface
│   ├── index.html
│   ├── styles.css
│   └── app.js
├── 📂 tests/                       # Unit tests
├── CMakeLists.txt
├── requirements.txt
├── setup.py
└── README.md
```

---

## 🚀 Installation

### Prerequisites
- Python 3.8+
- CMake 3.14+ (for C++ build)
- C++17 compatible compiler (optional)

### Quick Start (Python only)

```bash
# Clone the repository
git clone https://github.com/ElevateDynasty/Sorting-Visualizer-CPP.git
cd Sorting-Visualizer-CPP

# Install dependencies
pip install -r requirements.txt

# Run the visualizer
cd src/visualization
python main.py
```

### Full Build (with C++ backend)

```bash
# Create build directory
mkdir build && cd build

# Configure and build
cmake .. -DBUILD_PYTHON=ON -DBUILD_TESTS=ON
cmake --build .

# Install the package
pip install -e ..
```

---

## 🎮 Usage

### GUI Mode (Default)
```bash
python main.py                          # Opens matplotlib visualizer
python main.py --algorithm quick        # Start with Quick Sort
python main.py --size 100               # Use 100 elements
```

### CLI Mode
```bash
python main.py --cli                    # Text-based output
python main.py --cli --algorithm merge --size 50
```

### Compare Mode
```bash
python main.py --compare                # Compare all algorithms
python main.py --compare --size 200     # Larger comparison
```

### Info Mode
```bash
python main.py --info                   # Show all algorithm details
```

---

## ⚔️ Battle Mode

**Race sorting algorithms against each other with a live leaderboard!**

```bash
# Battle all 10 algorithms
python main.py --battle --size 100 --rounds 5

# Battle specific algorithms
python main.py --battle --algorithms bubble quick merge heap --rounds 3

# Different array types
python main.py --battle --type reversed --rounds 5
```

### Battle Features
- 🏆 **Points System** - 1st place gets N points, 2nd gets N-1, etc.
- 🥇🥈🥉 **Medals** - Top 3 get gold, silver, bronze
- 📊 **Live Leaderboard** - Updates after each round
- 📈 **Performance Analysis** - Fastest, fewest comparisons, fewest swaps
- 🎊 **Champion Announcement** - Final winner with detailed stats

### Sample Output
```
🏆 FINAL LEADERBOARD 🏆
======================================================================
Rank  Algorithm                Points    Wins    Avg Time (ms)
----------------------------------------------------------------------
🥇 #1  Counting Sort            30        3       0.1703
🥈 #2  Radix Sort               27        0       0.4241
🥉 #3  Shell Sort               22        0       1.8776
   #4  Quick Sort               21        0       2.7991
...

🎊 CHAMPION: Counting Sort 🎊
   Total Points: 30
   Round Wins: 3/3
   Average Time: 0.1703 ms
```

---

## 🌐 Web Interface

Open `web/index.html` in your browser for a web-based visualizer with:
- Algorithm selection dropdown
- Speed control slider
- Array size adjustment
- Real-time statistics panel
- Start/Stop/Reset controls

---

## 📋 Command Reference

| Option | Short | Description |
|--------|-------|-------------|
| `--algorithm` | `-a` | Sorting algorithm (bubble, quick, merge, etc.) |
| `--size` | `-s` | Array size (default: 50) |
| `--type` | `-t` | Array type (random, reversed, sorted, nearly_sorted, few_unique) |
| `--cli` | `-c` | Run in CLI mode |
| `--compare` | | Compare all algorithms |
| `--battle` | `-b` | Battle mode with leaderboard |
| `--rounds` | `-r` | Number of battle rounds |
| `--algorithms` | | Specific algorithms for battle |
| `--info` | `-i` | Show algorithm information |

---

## 🧪 Running Tests

```bash
# Python tests
pytest tests/test_visualizer.py -v

# C++ tests (after building)
cd build && ctest --output-on-failure
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Made with ❤️ for DSA enthusiasts**

⭐ Star this repo if you find it helpful!

</div>