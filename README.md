Repository: https://github.com/20121113jp/dependency-doctor

# Dependency Doctor

**Intelligent dependency health checker & upgrade recommendation engine**

## Overview

Dependency Doctor analyzes your project dependencies for security vulnerabilities, outdated packages, version conflicts, and circular dependencies—providing smart upgrade recommendations.

## Features

- 🔐 **Vulnerability Scan**: CVE detection for known issues
- 📦 **Version Conflict Detection**: Finds incompatible version constraints
- 🔄 **Circular Dependency Check**: Prevents deadlocks and import issues
- ⬆️ **Smart Upgrades**: Recommends safe version bumps with risk assessment
- 📊 **Dependency Tree**: Visualizes full dependency graph
- 🎯 **Security Audit**: Reports outdated packages with exploits

## Usage

```bash
# Scan dependencies
python scan.py /path/to/project

# Generate upgrade recommendations
python scan.py /path/to/project --recommend upgrades

# Check specific language (python, javascript, go)
python scan.py /path/to/project --lang python

# Generate dependency tree
python scan.py /path/to/project --tree
```

## Output Example

```json
{
  "project": "myapp",
  "total_dependencies": 42,
  "vulnerabilities": [
    {
      "package": "requests",
      "current": "2.25.0",
      "vulnerable_to": "CVE-2021-12345",
      "severity": "HIGH",
      "fix_version": "2.28.0"
    }
  ],
  "circular_dependencies": [],
  "upgrade_recommendations": []
}
```

## Requirements

- Python 3.11+
- No external dependencies

## License

MIT
