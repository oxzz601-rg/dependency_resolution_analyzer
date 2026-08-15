import argparse
import os
import re
from utils.helper import DependencyAnalyzer

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Dependency Resolution Analyzer')
    parser.add_argument('--project_path', type=str, help='Path to the project directory')
    args = parser.parse_args()
    analyzer = DependencyAnalyzer(args.project_path)
    analyzer.analyze_dependencies()
