import unittest
from unittest.mock import Mock
from utils.helper import DependencyAnalyzer

class TestDependencyAnalyzer(unittest.TestCase):
    def test_analyze_dependencies(self):
        # Mock project path and file structure
        project_path = '/path/to/project'
        analyzer = DependencyAnalyzer(project_path)
        # Mock file content with imports
        file_content = 'import os\nimport sys'
        # Mock file reading and writing
        with open('test_file.py', 'w') as f:
            f.write(file_content)
        # Analyze dependencies
        analyzer.analyze_dependencies()
        # Assert dependencies are correctly extracted
        self.assertEqual(analyzer.dependencies['test_file.py'], ['os', 'sys'])
        # Clean up
        os.remove('test_file.py')

if __name__ == '__main__':
    unittest.main()