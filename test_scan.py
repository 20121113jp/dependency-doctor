"""Tests for Dependency Doctor"""

import tempfile
import json
from pathlib import Path
from scan import DependencyDoctor


def test_dependency_doctor():
    """Test dependency doctor scanning"""
    with tempfile.TemporaryDirectory() as tmpdir:
        # Create mock requirements
        req_file = Path(tmpdir) / 'requirements.txt'
        req_file.write_text('''
requests==2.25.0
django==3.0.0
flask>=1.1.0
numpy
pandas
''')
        
        doctor = DependencyDoctor(tmpdir)
        results = doctor.scan_project()
        
        assert results['total_dependencies'] > 0
        assert 'vulnerabilities' in results
        print(json.dumps(results, indent=2))


if __name__ == '__main__':
    test_dependency_doctor()
    print("✓ Tests passed")
