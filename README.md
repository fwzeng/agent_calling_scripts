# Script Agent

An intelligent Python agent that can search for and execute Python or R scripts based on natural language user requests.

## Features

- 🔍 **Intelligent Search**: Finds scripts by analyzing names, descriptions, keywords, and content
- 🐍 **Python Support**: Execute Python scripts with full argument passing
- 📊 **R Support**: Execute R scripts (requires R/Rscript installation)
- 📝 **Metadata Extraction**: Automatically extracts docstrings and comments for better matching
- 🎯 **Relevance Scoring**: Ranks scripts by relevance to your request
- 🚀 **Easy to Use**: Simple CLI interface with interactive or auto-execute modes

## Installation

No external dependencies required! The agent uses only Python's standard library.

```bash
# No pip install needed - just run it!
python script_agent.py --help
```

For R script support, ensure R is installed:
- Windows: Download from [CRAN](https://cran.r-project.org/)
- Linux: `sudo apt-get install r-base`
- macOS: `brew install r`

## Usage

### Basic Usage

Search for and execute a script interactively:

```bash
python script_agent.py "analyze data" --auto
```

**Note**: By default, the agent searches `C:\Users\fwzen\Documents\03_Learning\LLM\Projects` and all subdirectories. You can override this with `--search-paths`.

### Command-Line Options

```
python script_agent.py [REQUEST] [OPTIONS]

Arguments:
  REQUEST               Natural language request (if omitted, enters interactive mode)
  --search-paths, -s   One or more directories to search for scripts 
                       (default: C:\Users\fwzen\Documents\03_Learning\LLM\Projects)
  --args, -a           Arguments to pass to the selected script
  --auto               Automatically execute the best match
  --rebuild-index      Force rebuild the script index
```

### Examples

**Example 1: Interactive mode (default search path)**
```bash
python script_agent.py
```

**Example 2: Direct request (default search path)**
```bash
python script_agent.py "data visualization" --auto
```

**Example 3: Auto-execute with arguments (default search path)**
```bash
python script_agent.py "process csv file" --args data.csv --auto
```

**Example 4: Search custom directories**
```bash
python script_agent.py "machine learning model" --search-paths C:\Custom\Path --auto
```

## Using as a Library

You can also import and use the ScriptAgent in your own Python code:

```python
from script_agent import ScriptAgent

# Initialize agent with search paths
agent = ScriptAgent(search_paths=['../scripts', '../tools'])

# Search for scripts
results = agent.search_scripts("data analysis", top_k=5)

# Execute a script
result = agent.run("plot graph", args=['data.csv'], auto_execute=True)
```

## How It Works

1. **Indexing**: The agent scans all specified directories for `.py` and `.R` files
2. **Metadata Extraction**: Extracts docstrings, comments, and keywords from each script
3. **Relevance Scoring**: Calculates a relevance score based on:
   - Script name similarity (40% weight)
   - Description match (30% weight)
   - Keyword overlap (20% weight)
   - Content similarity (10% weight)
4. **Execution**: Runs the selected script with proper environment and argument handling

## Best Practices

### For Script Authors

Make your scripts easier to find by including descriptive docstrings:

**Python:**
```python
"""
This script analyzes sales data and generates monthly reports.
Supports CSV and Excel input formats.
"""
```

**R:**
```r
# Data Visualization Tool
# Creates scatter plots and histograms from numeric datasets
# Requires: ggplot2, dplyr
```

### For Agent Users

- Use descriptive, natural language requests
- Include key terms from what you're looking for
- Examples of good requests:
  - "analyze sales data"
  - "visualize time series"
  - "machine learning classification"
  - "process csv files"

## Script Directory Structure

The agent searches recursively, so you can organize scripts however you like:

```
scripts/
├── data_analysis/
│   ├── analyze_sales.py
│   └── customer_segmentation.R
├── visualization/
│   ├── plot_timeseries.py
│   └── create_dashboard.R
└── utilities/
    ├── data_cleaner.py
    └── file_converter.py
```

## Troubleshooting

**"No matching scripts found"**
- Check that your search paths are correct
- Ensure scripts exist in the specified directories
- Try more general search terms

**"Rscript not found"**
- Install R on your system
- Ensure Rscript is in your system PATH

**Scripts not being found**
- Use `--rebuild-index` to force reindexing
- Check file permissions on script directories

## License

MIT License - Feel free to use and modify!

