# Script Agent - Quick Reference Card

## Installation
```bash
# No installation needed! Just run:
python script_agent.py --help
```

## Command Syntax
```bash
python script_agent.py [QUERY] [OPTIONS]
```

**Default Search Path**: `C:\Users\fwzen\Documents\03_Learning\LLM\Projects` (and all subdirectories)

## Common Commands

### Interactive Mode (uses default path)
```bash
python script_agent.py
```

### Auto-Execute Best Match (uses default path)
```bash
python script_agent.py "query" --auto
```

### Pass Arguments to Script (uses default path)
```bash
python script_agent.py "query" --args arg1 arg2 --auto
```

### Custom Search Directory
```bash
python script_agent.py "query" --search-paths C:\Custom\Path --auto
```

## Options Reference

| Option | Short | Description |
|--------|-------|-------------|
| `--search-paths` | `-s` | Directories to search (default: C:\Users\fwzen\Documents\03_Learning\LLM\Projects) |
| `--args` | `-a` | Arguments to pass to script |
| `--auto` | | Auto-execute best match |
| `--rebuild-index` | | Force rebuild script index |
| `--help` | `-h` | Show help message |

## Python API

### Basic Usage
```python
from script_agent import ScriptAgent

# Initialize
agent = ScriptAgent(search_paths=['./scripts'])

# Search
results = agent.search_scripts("query", top_k=5)

# Execute
result = agent.execute_script(script_path, args=['arg1'])

# Run (search + execute)
result = agent.run("query", args=['arg1'], auto_execute=True)
```

### Agent Methods

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `__init__()` | `search_paths`, `openai_api_key` | Agent | Initialize agent |
| `search_scripts()` | `user_request`, `top_k` | List of results | Search for scripts |
| `execute_script()` | `script_path`, `args` | CompletedProcess | Execute a script |
| `run()` | `user_request`, `args`, `auto_execute` | CompletedProcess | Search and execute |

## Query Examples

| What You Want | Query Example |
|--------------|---------------|
| Data analysis | `"analyze data"` |
| File processing | `"process files"` |
| Visualization | `"create plot"` or `"visualize"` |
| Machine learning | `"train model"` or `"ml classification"` |
| Report generation | `"generate report"` |
| Data cleaning | `"clean data"` |
| Backup/automation | `"backup files"` |
| Statistical analysis | `"statistics"` or `"ANOVA"` |

## Tips

### Write Better Scripts
```python
"""
Script Description
What this script does and what it's for.
Keywords: analysis, data, csv, statistics
"""
```

### Name Scripts Descriptively
- ✅ `analyze_sales_data.py`
- ❌ `script1.py`

### Organize Scripts
```
scripts/
├── analytics/
├── automation/
└── reports/
```

## Troubleshooting

| Problem | Solution |
|---------|----------|
| No scripts found | Check `--search-paths` is correct |
| Wrong script found | Use more specific query terms |
| R script fails | Install R, ensure `Rscript` in PATH |
| Permission error | Check file permissions |

## Testing

```bash
# Run test suite
python test_agent.py

# Run examples
python example_usage.py
```

## Platform Notes

### Windows
```bash
python script_agent.py "query" --search-paths C:\Scripts D:\Tools
```

### Linux/Mac
```bash
python script_agent.py "query" --search-paths ~/scripts /opt/tools
```

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success |
| 1 | Script execution failed |
| Other | Script-specific error |

## Getting Help

1. Read [README.md](README.md) for full documentation
2. Check [QUICKSTART.md](QUICKSTART.md) for tutorials
3. See [DEMO.md](DEMO.md) for examples
4. Run `python script_agent.py --help`

---

**Remember**: The agent searches by meaning, not exact text. Use natural language!

