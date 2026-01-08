# Script Agent Configuration

## Default Search Path

The Script Agent is now pre-configured with a default search path for maximum convenience.

### Current Configuration

**Default Search Directory**: 
```
C:\Users\fwzen\Documents\03_Learning\LLM\Projects
```

The agent automatically searches this directory and **all subdirectories** recursively for Python (`.py`) and R (`.R`, `.r`) scripts.

## Usage

### Using Default Search Path (Recommended)

Simply run the agent without specifying `--search-paths`:

```bash
# Interactive mode
python script_agent.py

# Direct query
python script_agent.py "your query" --auto

# With arguments
python script_agent.py "process data" --args input.csv --auto
```

### Overriding the Default

If you need to search a different directory, use `--search-paths`:

```bash
# Single custom directory
python script_agent.py "query" --search-paths "C:\Custom\Path" --auto

# Multiple custom directories
python script_agent.py "query" --search-paths "C:\Path1" "D:\Path2" --auto
```

## Customizing the Default Path

To change the default search path permanently, edit `script_agent.py`:

1. Open `script_agent.py` in a text editor
2. Find the `main()` function (around line 405)
3. Locate this line:
   ```python
   DEFAULT_SEARCH_PATH = r'C:\Users\fwzen\Documents\03_Learning\LLM\Projects'
   ```
4. Change it to your desired path:
   ```python
   DEFAULT_SEARCH_PATH = r'C:\Your\New\Default\Path'
   ```
5. Save the file

### Example: Setting Multiple Default Paths

If you want to search multiple directories by default:

```python
DEFAULT_SEARCH_PATHS = [
    r'C:\Users\fwzen\Documents\03_Learning\LLM\Projects',
    r'C:\Users\fwzen\Documents\Scripts',
    r'D:\Work\Tools'
]
```

Then change:
```python
default=[DEFAULT_SEARCH_PATH],
```

To:
```python
default=DEFAULT_SEARCH_PATHS,
```

## Benefits of Default Search Path

✅ **Convenience**: No need to type `--search-paths` every time
✅ **Speed**: Faster command entry
✅ **Consistency**: Always searches your main script repository
✅ **Flexibility**: Can still override when needed

## How It Works

1. When you run the agent without `--search-paths`, it uses the default
2. The agent recursively scans the directory for `.py`, `.R`, and `.r` files
3. It builds an index with metadata (docstrings, comments, keywords)
4. Your query is matched against this index
5. Results are ranked by relevance

## Viewing Current Configuration

To see the current default path, run:

```bash
python script_agent.py --help
```

Look for the `--search-paths` option, which shows the default value.

## Performance Note

The agent indexes all scripts on every run. If you have many scripts (hundreds or thousands), the initial indexing may take a few seconds. The search and execution are still fast.

Future enhancements could include caching the index for better performance.

## Examples

### Example 1: Quick Search (Default Path)
```bash
python script_agent.py "hello world" --auto
```
Searches: `C:\Users\fwzen\Documents\03_Learning\LLM\Projects`

### Example 2: Custom Path
```bash
python script_agent.py "hello world" --search-paths "C:\MyScripts" --auto
```
Searches: `C:\MyScripts` (overrides default)

### Example 3: Multiple Paths
```bash
python script_agent.py "data analysis" --search-paths "C:\Scripts" "D:\Projects" --auto
```
Searches: Both `C:\Scripts` and `D:\Projects`

## Troubleshooting

### Issue: "No scripts found"
**Possible causes:**
- No `.py` or `.R` files in the default directory
- Scripts are in a different location

**Solutions:**
1. Check that scripts exist in `C:\Users\fwzen\Documents\03_Learning\LLM\Projects`
2. Use `--search-paths` to point to the correct location
3. Update the default path in `script_agent.py`

### Issue: Slow indexing
**Cause:** Many scripts in the default directory

**Solutions:**
1. Use `--search-paths` to limit the search scope
2. Organize scripts in subdirectories
3. Consider implementing caching (future enhancement)

### Issue: Scripts not found from subdirectories
**This should not happen** - the agent searches recursively. If it does:
1. Verify the script has `.py`, `.R`, or `.r` extension
2. Check file permissions
3. Ensure the file is not hidden

## Related Documentation

- [README.md](README.md) - Full documentation
- [00_START_HERE.md](00_START_HERE.md) - Quick start guide
- [QUICK_REFERENCE.md](QUICK_REFERENCE.md) - Command reference

---

**Summary**: The agent now defaults to searching `C:\Users\fwzen\Documents\03_Learning\LLM\Projects` recursively, making it much easier to use without typing long paths every time!

