#!/usr/bin/env python3
"""
Sorting Visualizer - Main Entry Point

A visual demonstration of various sorting algorithms with real-time
animation, statistics tracking, and performance analysis.

Usage:
    python main.py                    # Run with default settings
    python main.py --algorithm quick  # Run with Quick Sort
    python main.py --size 100         # Run with 100 elements
    python main.py --cli              # Run in CLI mode
"""

import argparse
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from visualizer import SortingVisualizer, run_sort, SortResult
from utils import (
    generate_array, ArrayType, get_algorithm_names, 
    get_algorithm_info, print_array, ALGORITHM_INFO
)


def print_banner():
    """Print the welcome banner."""
    banner = """
╔══════════════════════════════════════════════════════════════╗
║                   SORTING VISUALIZER                         ║
║         A DSA Project - Sorting Algorithm Visualization       ║
╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)


def print_algorithm_info():
    """Print information about all available algorithms."""
    print("\n" + "="*60)
    print("AVAILABLE SORTING ALGORITHMS")
    print("="*60)
    
    for name, info in ALGORITHM_INFO.items():
        print(f"\n📊 {name}")
        print(f"   Time Complexity:")
        print(f"      Best:    {info['time_best']}")
        print(f"      Average: {info['time_avg']}")
        print(f"      Worst:   {info['time_worst']}")
        print(f"   Space Complexity: {info['space']}")
        print(f"   Stable: {'Yes' if info.get('stable', False) else 'No'}")
        print(f"   Description: {info['description']}")
    
    print("\n" + "="*60)


def run_cli_mode(algorithm: str, size: int, array_type: str):
    """Run the visualizer in CLI mode (text-based output)."""
    print_banner()
    
    # Map array type string to enum
    array_type_map = {
        'random': ArrayType.RANDOM,
        'nearly_sorted': ArrayType.NEARLY_SORTED,
        'reversed': ArrayType.REVERSED,
        'sorted': ArrayType.SORTED,
        'few_unique': ArrayType.FEW_UNIQUE,
    }
    arr_type = array_type_map.get(array_type.lower(), ArrayType.RANDOM)
    
    # Map algorithm short name to full name
    algo_map = {
        'bubble': 'Bubble Sort',
        'selection': 'Selection Sort',
        'insertion': 'Insertion Sort',
        'quick': 'Quick Sort',
        'merge': 'Merge Sort',
        'heap': 'Heap Sort',
        'shell': 'Shell Sort',
        'radix': 'Radix Sort',
        'counting': 'Counting Sort',
        'cocktail': 'Cocktail Shaker Sort',
    }
    algo_name = algo_map.get(algorithm.lower(), algorithm)
    if algo_name not in ALGORITHM_INFO:
        algo_name = 'Bubble Sort'
    
    # Generate array
    arr = generate_array(size, arr_type)
    
    print(f"\n🔧 Configuration:")
    print(f"   Algorithm: {algo_name}")
    print(f"   Array Size: {size}")
    print(f"   Array Type: {array_type}")
    
    print(f"\n📋 Original Array:")
    print_array(arr, "   Input")
    
    # Run sorting
    print(f"\n⏳ Running {algo_name}...")
    result = run_sort(algo_name, arr)
    
    print(f"\n✅ Sorted Array:")
    print_array(result.sorted_array, "   Output")
    
    # Print statistics
    print(f"\n📈 Statistics:")
    print(f"   Comparisons:    {result.stats.comparisons:,}")
    print(f"   Swaps:          {result.stats.swaps:,}")
    print(f"   Array Accesses: {result.stats.array_accesses:,}")
    print(f"   Time:           {result.stats.time_ms:.4f} ms")
    print(f"   Total Steps:    {len(result.steps):,}")
    
    # Print complexity info
    info = get_algorithm_info(algo_name)
    print(f"\n📊 Complexity Analysis:")
    print(f"   Time (Best):    {info['time_best']}")
    print(f"   Time (Average): {info['time_avg']}")
    print(f"   Time (Worst):   {info['time_worst']}")
    print(f"   Space:          {info['space']}")
    
    print("\n" + "="*60)
    print("Thank you for using Sorting Visualizer!")
    print("="*60 + "\n")


def run_battle_mode(size: int, array_type: str, rounds: int = 3, selected_algorithms: list = None):
    """Run battle mode with animated leaderboard across multiple rounds."""
    from visualizer import BattleVisualizer, run_sort
    
    print_banner()
    print("\n" + "="*70)
    print("⚔️  SORTING ALGORITHM BATTLE MODE ⚔️".center(70))
    print("="*70)
    
    # Map array type string to enum
    array_type_map = {
        'random': ArrayType.RANDOM,
        'nearly_sorted': ArrayType.NEARLY_SORTED,
        'reversed': ArrayType.REVERSED,
        'sorted': ArrayType.SORTED,
        'few_unique': ArrayType.FEW_UNIQUE,
    }
    arr_type = array_type_map.get(array_type.lower(), ArrayType.RANDOM)
    
    # Map short algorithm names to full names
    algo_map = {
        'bubble': 'Bubble Sort',
        'selection': 'Selection Sort',
        'insertion': 'Insertion Sort',
        'quick': 'Quick Sort',
        'merge': 'Merge Sort',
        'heap': 'Heap Sort',
        'shell': 'Shell Sort',
        'radix': 'Radix Sort',
        'counting': 'Counting Sort',
        'cocktail': 'Cocktail Shaker Sort',
    }
    
    # Determine which algorithms to battle
    if selected_algorithms:
        algorithms = [algo_map.get(a.lower(), a) for a in selected_algorithms 
                     if algo_map.get(a.lower(), a) in ALGORITHM_INFO]
    else:
        algorithms = list(ALGORITHM_INFO.keys())
    
    if len(algorithms) < 2:
        print("❌ Error: Need at least 2 algorithms for battle mode!")
        return
    
    print(f"\n🎮 Battle Configuration:")
    print(f"   Contestants: {len(algorithms)} algorithms")
    print(f"   Array Size: {size}")
    print(f"   Array Type: {array_type}")
    print(f"   Rounds: {rounds}")
    print(f"\n🥊 Competitors:")
    for i, algo in enumerate(algorithms, 1):
        print(f"   {i}. {algo}")
    
    # Track overall scores
    overall_scores = {algo: {'points': 0, 'total_time': 0, 'wins': 0, 'total_comparisons': 0, 'total_swaps': 0} for algo in algorithms}
    
    print("\n" + "="*70)
    
    # Run multiple rounds
    for round_num in range(1, rounds + 1):
        print(f"\n🔔 ROUND {round_num} OF {rounds}")
        print("-"*40)
        
        # Generate new array for this round (same for all algorithms)
        round_array = generate_array(size, arr_type)
        print(f"   Test array: {round_array[:5]}... (first 5 elements)")
        
        round_results = []
        
        for algo_name in algorithms:
            arr_copy = round_array.copy()
            result = run_sort(algo_name, arr_copy)
            round_results.append((algo_name, result))
            
            # Update overall stats
            overall_scores[algo_name]['total_time'] += result.stats.time_ms
            overall_scores[algo_name]['total_comparisons'] += result.stats.comparisons
            overall_scores[algo_name]['total_swaps'] += result.stats.swaps
        
        # Sort by time for this round
        round_results.sort(key=lambda x: x[1].stats.time_ms)
        
        # Award points (1st place: n points, 2nd: n-1, etc.)
        points_available = len(algorithms)
        for rank, (name, result) in enumerate(round_results, 1):
            points = points_available - rank + 1
            overall_scores[name]['points'] += points
            if rank == 1:
                overall_scores[name]['wins'] += 1
        
        # Print round results
        print(f"\n   Round {round_num} Results:")
        for rank, (name, result) in enumerate(round_results, 1):
            medal = "🥇" if rank == 1 else "🥈" if rank == 2 else "🥉" if rank == 3 else "  "
            points = points_available - rank + 1
            print(f"   {medal} #{rank} {name:<22} {result.stats.time_ms:>8.4f} ms  (+{points} pts)")
    
    # Final Leaderboard
    print("\n" + "="*70)
    print("🏆 FINAL LEADERBOARD 🏆".center(70))
    print("="*70)
    
    # Sort by points, then by total time
    final_ranking = sorted(overall_scores.items(), 
                          key=lambda x: (-x[1]['points'], x[1]['total_time']))
    
    print(f"\n{'Rank':<6}{'Algorithm':<25}{'Points':<10}{'Wins':<8}{'Avg Time (ms)':<15}{'Comparisons':<15}")
    print("-"*79)
    
    for rank, (name, stats) in enumerate(final_ranking, 1):
        avg_time = stats['total_time'] / rounds
        medal = "🥇" if rank == 1 else "🥈" if rank == 2 else "🥉" if rank == 3 else "  "
        print(f"{medal} #{rank:<3}{name:<25}{stats['points']:<10}{stats['wins']:<8}{avg_time:<15.4f}{stats['total_comparisons']:<15,}")
    
    # Champion announcement
    champion = final_ranking[0]
    print("\n" + "="*70)
    print(f"\n🎊 CHAMPION: {champion[0]} 🎊".center(70))
    print(f"   Total Points: {champion[1]['points']}")
    print(f"   Round Wins: {champion[1]['wins']}/{rounds}")
    print(f"   Average Time: {champion[1]['total_time']/rounds:.4f} ms")
    
    # Runner-up stats
    if len(final_ranking) > 1:
        runner_up = final_ranking[1]
        print(f"\n🥈 Runner-up: {runner_up[0]}")
        print(f"   Total Points: {runner_up[1]['points']}")
    
    # Performance analysis
    print("\n" + "="*70)
    print("📊 PERFORMANCE ANALYSIS")
    print("="*70)
    
    # Fastest algorithm
    fastest = min(overall_scores.items(), key=lambda x: x[1]['total_time'])
    print(f"\n⚡ Fastest Overall: {fastest[0]} ({fastest[1]['total_time']/rounds:.4f} ms avg)")
    
    # Fewest comparisons
    least_comparisons = min(overall_scores.items(), key=lambda x: x[1]['total_comparisons'])
    print(f"🔍 Fewest Comparisons: {least_comparisons[0]} ({least_comparisons[1]['total_comparisons']:,} total)")
    
    # Fewest swaps
    least_swaps = min(overall_scores.items(), key=lambda x: x[1]['total_swaps'])
    print(f"🔄 Fewest Swaps: {least_swaps[0]} ({least_swaps[1]['total_swaps']:,} total)")
    
    print("\n" + "="*70)
    print("Thank you for watching the Sorting Algorithm Battle!")
    print("="*70 + "\n")
    
    # Ask if user wants visual battle
    print("\n💡 TIP: For animated visual battle, use:")
    print("   python main.py --battle-visual")


def run_compare_mode(size: int, array_type: str):
    """Compare all sorting algorithms on the same array."""
    print_banner()
    print("\n🏁 ALGORITHM COMPARISON MODE")
    print("="*60)
    
    # Map array type string to enum
    array_type_map = {
        'random': ArrayType.RANDOM,
        'nearly_sorted': ArrayType.NEARLY_SORTED,
        'reversed': ArrayType.REVERSED,
        'sorted': ArrayType.SORTED,
        'few_unique': ArrayType.FEW_UNIQUE,
    }
    arr_type = array_type_map.get(array_type.lower(), ArrayType.RANDOM)
    
    # Generate a single array for fair comparison
    original_arr = generate_array(size, arr_type)
    
    print(f"\n🔧 Test Configuration:")
    print(f"   Array Size: {size}")
    print(f"   Array Type: {array_type}")
    
    print(f"\n📋 Test Array (first 10 elements):")
    print(f"   {original_arr[:10]}..." if len(original_arr) > 10 else f"   {original_arr}")
    
    # Run all algorithms and collect results
    results = []
    algorithms = list(ALGORITHM_INFO.keys())
    
    print(f"\n⏳ Running {len(algorithms)} algorithms...\n")
    
    for algo_name in algorithms:
        arr_copy = original_arr.copy()
        result = run_sort(algo_name, arr_copy)
        results.append((algo_name, result))
        print(f"   ✓ {algo_name}: {result.stats.time_ms:.4f} ms")
    
    # Sort results by time
    results.sort(key=lambda x: x[1].stats.time_ms)
    
    # Print comparison table
    print("\n" + "="*80)
    print(f"{'Algorithm':<25} {'Time (ms)':<12} {'Comparisons':<15} {'Swaps':<12} {'Rank'}")
    print("="*80)
    
    for rank, (name, result) in enumerate(results, 1):
        medal = "🥇" if rank == 1 else "🥈" if rank == 2 else "🥉" if rank == 3 else "  "
        print(f"{medal} {name:<22} {result.stats.time_ms:<12.4f} {result.stats.comparisons:<15,} {result.stats.swaps:<12,} #{rank}")
    
    print("="*80)
    
    # Winner announcement
    winner_name, winner_result = results[0]
    print(f"\n🏆 WINNER: {winner_name}")
    print(f"   Completed in {winner_result.stats.time_ms:.4f} ms with {winner_result.stats.comparisons:,} comparisons")
    
    print("\n" + "="*60)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='Sorting Algorithm Visualizer',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                          # Run GUI visualizer
  python main.py --cli                    # Run in CLI mode
  python main.py --algorithm quick        # Use Quick Sort
  python main.py --size 100               # Use 100 elements
  python main.py --compare                # Compare all algorithms
  python main.py --info                   # Show algorithm info
        """
    )
    
    parser.add_argument(
        '--algorithm', '-a',
        type=str,
        default='bubble',
        choices=['bubble', 'selection', 'insertion', 'quick', 'merge', 
                 'heap', 'shell', 'radix', 'counting', 'cocktail'],
        help='Sorting algorithm to use (default: bubble)'
    )
    
    parser.add_argument(
        '--size', '-s',
        type=int,
        default=50,
        help='Size of the array to sort (default: 50)'
    )
    
    parser.add_argument(
        '--type', '-t',
        type=str,
        default='random',
        choices=['random', 'nearly_sorted', 'reversed', 'sorted', 'few_unique'],
        help='Type of array to generate (default: random)'
    )
    
    parser.add_argument(
        '--cli', '-c',
        action='store_true',
        help='Run in CLI mode (no GUI)'
    )
    
    parser.add_argument(
        '--compare',
        action='store_true',
        help='Compare all algorithms on the same array'
    )
    
    parser.add_argument(
        '--battle', '-b',
        action='store_true',
        help='Battle mode: Race multiple algorithms with animated leaderboard'
    )
    
    parser.add_argument(
        '--rounds', '-r',
        type=int,
        default=3,
        help='Number of rounds for battle mode (default: 3)'
    )
    
    parser.add_argument(
        '--algorithms',
        type=str,
        nargs='+',
        default=None,
        help='Specific algorithms to battle (e.g., --algorithms bubble quick merge)'
    )
    
    parser.add_argument(
        '--info', '-i',
        action='store_true',
        help='Show information about all algorithms'
    )
    
    args = parser.parse_args()
    
    if args.info:
        print_banner()
        print_algorithm_info()
        return
    
    if args.compare:
        run_compare_mode(args.size, args.type)
        return
    
    if args.battle:
        run_battle_mode(args.size, args.type, args.rounds, args.algorithms)
        return
    
    if args.cli:
        run_cli_mode(args.algorithm, args.size, args.type)
        return
    
    # Run GUI mode
    print_banner()
    print("Starting GUI visualizer...")
    print("Use the controls to select algorithms and start sorting.\n")
    
    visualizer = SortingVisualizer(
        array_size=args.size,
        array_type=ArrayType.RANDOM
    )
    visualizer.run()


if __name__ == "__main__":
    main()