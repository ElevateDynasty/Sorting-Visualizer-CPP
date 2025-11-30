#!/usr/bin/env python3
"""
Setup script for the Sorting Visualizer package.

This package provides:
- Multiple sorting algorithm implementations with visualization support
- Real-time animated visualization using matplotlib
- Statistics tracking (comparisons, swaps, array accesses, time)
- Optional C++ backend for enhanced performance

Usage:
    pip install -e .              # Install in development mode
    pip install .                 # Install normally
    python -m visualization.main  # Run the visualizer
"""

from setuptools import setup, find_packages
import os

# Read long description from README
here = os.path.abspath(os.path.dirname(__file__))
with open(os.path.join(here, 'README.md'), encoding='utf-8') as f:
    long_description = f.read()

setup(
    name='sorting-visualizer',
    version='1.0.0',
    author='DSA Project Team',
    author_email='example@email.com',
    description='A visual demonstration of sorting algorithms with real-time animation',
    long_description=long_description,
    long_description_content_type='text/markdown',
    url='https://github.com/example/sorting-visualizer',
    license='MIT',
    
    # Package configuration
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    
    # Python version requirement
    python_requires='>=3.8',
    
    # Dependencies
    install_requires=[
        'numpy>=1.20.0',
        'matplotlib>=3.5.0',
    ],
    
    # Optional dependencies
    extras_require={
        'dev': [
            'pytest>=7.0.0',
            'pytest-cov>=4.0.0',
            'flake8>=5.0.0',
            'black>=22.0.0',
        ],
        'cpp': [
            'pybind11>=2.10.0',
        ],
        'web': [
            'flask>=2.0.0',
        ],
    },
    
    # Entry points for command-line scripts
    entry_points={
        'console_scripts': [
            'sorting-visualizer=visualization.main:main',
            'sort-viz=visualization.main:main',
        ],
    },
    
    # Package metadata
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Education',
        'Intended Audience :: Developers',
        'Topic :: Education',
        'Topic :: Scientific/Engineering :: Visualization',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: C++',
        'Operating System :: OS Independent',
    ],
    
    keywords='sorting, algorithms, visualization, education, dsa, data-structures',
    
    # Include additional files
    include_package_data=True,
    package_data={
        '': ['*.css', '*.html', '*.js'],
    },
)