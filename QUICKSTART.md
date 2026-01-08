# Quick Start Guide

Get started with Script Agent in 5 minutes!

## 1. Test with Example Scripts

The project includes example scripts to test the agent:

```bash
# Run the usage examples
python example_usage.py
```

**Note**: The agent now automatically searches `C:\Users\fwzen\Documents\03_Learning\LLM\Projects` and all subdirectories by default.

## 2. Interactive Mode

Try the interactive mode to search for scripts:

```bash
python script_agent.py
```

When prompted, try queries like:
- "hello world"
- "data analysis"
- "machine learning"
- "visualization"

## 3. Direct Command

Execute the best match automatically:

```bash
python script_agent.py "hello world" --auto
```

## 4. With Arguments

Pass arguments to the selected script:

```bash
python script_agent.py "process file" --args sample.txt --auto
```

## 5. Use Your Own Scripts

The agent already searches all your scripts in `C:\Users\fwzen\Documents\03_Learning\LLM\Projects`:

```bash
python script_agent.py "your request" --auto
```

Or override to search a different directory:

```bash
# Custom directory
python script_agent.py "your request" --search-paths C:\Different\Path --auto
```

## Common Use Cases

### Use Case 1: Find Data Analysis Scripts
```bash
python script_agent.py "analyze csv data" --auto
```

### Use Case 2: Run R Visualization
```bash
python script_agent.py "create plot" --auto
```

### Use Case 3: Batch Processing
```bash
python script_agent.py "process images" --args *.jpg --quality 95 --auto
```

## Tips for Better Results

1. **Use descriptive script names**: `analyze_sales_data.py` is better than `script1.py`

2. **Add docstrings/comments**: The agent reads these to understand your scripts

3. **Include keywords**: Use relevant terms in your scripts that users might search for

4. **Organize scripts**: Group related scripts in subdirectories

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check out [example_usage.py](example_usage.py) to use the agent programmatically
- Customize the agent by modifying `script_agent.py`

---

**Need Help?** 
- Check that Python 3.6+ is installed
- For R scripts, ensure R/Rscript is in your PATH
- Use `--help` flag for command-line options

