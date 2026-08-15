import os
import re
from collections import defaultdict
from pathlib import Path

class DependencyAnalyzer:
    def __init__(self, project_path):
        self.project_path = project_path
        self.dependencies = defaultdict(list)

    def analyze_dependencies(self):
        for root, dirs, files in os.walk(self.project_path):
            for file in files:
                if file.endswith('.py'):
                    file_path = os.path.join(root, file)
                    with open(file_path, 'r') as f:
                        content = f.read()
                        imports = re.findall(r'import\s+([a-zA-Z0-9_]+)', content)
                        for import_name in imports:
                            self.dependencies[file].append(import_name)
        self.print_dependencies()

    def print_dependencies(self):
        for file, deps in self.dependencies.items():
            print(f'{file}: {deps}'
)
