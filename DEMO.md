# Script Agent - Live Demo

This document shows real examples of using the Script Agent.

## Demo 1: Auto-Execute with Natural Language

Find and run a script using natural language:

```bash
python script_agent.py "hello world" --search-paths ./example_scripts --auto
```

**Output:**
- Automatically finds `hello_world.py` (50% relevance)
- Executes it immediately with auto flag
- Shows execution results

## Demo 2: Interactive Mode

Search interactively and choose which script to run:

```bash
python script_agent.py "data analysis" --search-paths ./example_scripts
```

**What happens:**
1. Agent searches for scripts related to "data analysis"
2. Shows ranked list of matching scripts
3. Prompts you to select which one to execute
4. Runs the selected script

## Demo 3: With Arguments

Pass arguments to the executed script:

```bash
python script_agent.py "process file" --search-paths ./example_scripts --args README.md --auto
```

**What happens:**
- Finds `file_processor.py`
- Executes it with `README.md` as an argument
- Script processes the specified file

## Demo 4: Machine Learning Script

Find and run ML-related scripts:

```bash
python script_agent.py "machine learning training model" --search-paths ./example_scripts --auto
```

**Output:**
- Finds `machine_learning_model.py` (45% relevance)
- Executes model training simulation
- Shows training progress and results

## Demo 5: Multiple Search Directories

Search across multiple directories:

```bash
python script_agent.py "visualization" --search-paths ./example_scripts C:\Scripts D:\Tools
```

**What happens:**
- Searches all specified directories recursively
- Finds Python (.py) and R (.R, .r) scripts
- Ranks by relevance across all locations

## Demo 6: Programmatic Usage

Use the agent in your own Python code:

```python
from script_agent import ScriptAgent

# Initialize agent
agent = ScriptAgent(search_paths=['./example_scripts', 'C:\\Scripts'])

# Search for scripts
results = agent.search_scripts("data visualization", top_k=5)

# View results
for script_info, score in results:
    print(f"{script_info['name']}: {score}%")

# Execute best match
if results:
    best_script = results[0][0]
    result = agent.execute_script(best_script['path'], args=['data.csv'])
    print(result.stdout)
```

## How Relevance Scoring Works

The agent calculates relevance based on:

1. **Script Name (40%)** - Does the filename match your query?
2. **Description (30%)** - Does the docstring/comment match?
3. **Keywords (20%)** - Does the script content have relevant keywords?
4. **Content (10%)** - Does the overall script content relate?

### Example Scoring

Query: `"analyze sales data"`

| Script Name | Score | Reason |
|-------------|-------|--------|
| `analyze_sales_data.py` | 95% | Perfect name match + relevant content |
| `data_analysis.py` | 70% | Partial name match + "data" in description |
| `sales_report.py` | 60% | "sales" in name + analysis in content |
| `visualization.py` | 25% | Only related through general data processing |

## Tips for Best Results

### 1. Use Descriptive Queries
- ✅ Good: "analyze customer sales data"
- ❌ Bad: "script"

### 2. Add Docstrings to Your Scripts
```python
"""
Customer Analysis Tool
Analyzes customer purchase patterns and generates reports.
Supports CSV and Excel formats.
"""
```

### 3. Organize Scripts Logically
```
scripts/
├── analytics/
│   ├── sales_analysis.py
│   └── customer_segmentation.py
├── reports/
│   ├── generate_report.py
│   └── export_data.py
└── automation/
    ├── backup_files.py
    └── cleanup_logs.py
```

### 4. Use Meaningful File Names
- ✅ `process_invoice_data.py`
- ✅ `generate_monthly_report.R`
- ❌ `script1.py`
- ❌ `temp.R`

## Testing Your Setup

Run the test suite to verify everything works:

```bash
python test_agent.py
```

Run the example usage demonstrations:

```bash
python example_usage.py
```

## Real-World Use Cases

### Use Case 1: Data Science Team
A team has hundreds of analysis scripts. Team members can find the right script using natural language:
```bash
python script_agent.py "time series forecasting" --search-paths ~/analytics-scripts
```

### Use Case 2: DevOps Automation
Operations team with many automation scripts:
```bash
python script_agent.py "backup database" --search-paths /opt/scripts --auto
```

### Use Case 3: Research Lab
Researchers with Python and R analysis scripts:
```bash
python script_agent.py "statistical analysis ANOVA" --search-paths ~/research/scripts
```

### Use Case 4: Personal Productivity
Individual developer with utility scripts:
```bash
python script_agent.py "convert images" --search-paths ~/my-scripts --args *.png --format jpg
```

## Troubleshooting

### Issue: No scripts found
**Solution:** Check your search path is correct and contains .py or .R files

### Issue: R script won't execute
**Solution:** Install R and ensure `Rscript` is in your system PATH

### Issue: Wrong script selected
**Solution:** Use more specific query terms or add better docstrings to scripts

### Issue: Unicode errors on Windows
**Solution:** Already handled! The agent automatically configures UTF-8 encoding

## Next Steps

1. Point the agent to your own script directories
2. Add descriptive docstrings to your existing scripts
3. Create a shortcut/alias for frequently used commands
4. Integrate the agent into your workflow
5. Share with your team!

---

**Questions or Issues?**
Check out the [README.md](README.md) for full documentation.

