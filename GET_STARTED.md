# Get Started with Script Agent in 2 Minutes!

## Step 1: Verify Installation (10 seconds)

```bash
python script_agent.py --help
```

You should see the help message. No installation needed! ✨

## Step 2: Run Tests (30 seconds)

```bash
python test_agent.py
```

Expected output: `Tests Passed: 5/5` ✅

## Step 3: Try Your First Search (20 seconds)

```bash
python script_agent.py "hello world" --search-paths ./example_scripts --auto
```

You should see:
- 🔍 Script indexing
- 🤖 Agent finding the best match
- 🐍 Script execution
- ✅ Success message with output

## Step 4: Interactive Mode (30 seconds)

```bash
python script_agent.py --search-paths ./example_scripts
```

When prompted, type: `machine learning`

You'll see:
1. List of matching scripts with relevance scores
2. Prompt to choose which one to run
3. Enter `1` and press Enter
4. Watch the script execute!

## Step 5: Use Your Own Scripts (30 seconds)

```bash
# Already configured! The agent automatically searches:
# C:\Users\fwzen\Documents\03_Learning\LLM\Projects (and all subdirectories)
python script_agent.py "your search query" --auto
```

Or search a different location:
```bash
python script_agent.py "data analysis" --search-paths "C:\Different\Path" --auto
```

## That's It! 🎉

You're now ready to use the Script Agent!

### What's Next?

**Learn More:**
- 📖 [README.md](README.md) - Full documentation
- 🎯 [DEMO.md](DEMO.md) - Live examples and use cases
- ⚡ [QUICK_REFERENCE.md](QUICK_REFERENCE.md) - Command cheat sheet

**See Examples:**
```bash
python example_usage.py
```

**Common Commands:**
```bash
# Auto-execute best match (uses default search path)
python script_agent.py "query" --auto

# With arguments (uses default search path)
python script_agent.py "process file" --args input.txt --auto

# Custom directory
python script_agent.py "query" --search-paths C:\Custom\Path --auto
```

**Default Search Path**: `C:\Users\fwzen\Documents\03_Learning\LLM\Projects` (recursively)

## Quick Tips

1. **Use descriptive queries**: Instead of "script", try "analyze sales data"
2. **Add docstrings to your scripts**: The agent reads them for better matching
3. **Use meaningful file names**: `process_data.py` not `script1.py`
4. **Organize in folders**: Group related scripts together

## Need Help?

- Check if Python 3.6+ is installed: `python --version`
- For R scripts: Install R and add to PATH
- All tests should pass: `python test_agent.py`

---

**Ready?** Go find and run your scripts! 🚀

