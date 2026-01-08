# Changelog

## Version 1.2 - Enhanced Intelligence Update

**Date**: January 7, 2026

### 🧠 Major Improvement: Smart Text Matching

The Script Agent is now much smarter at finding scripts!

#### What Changed

**Problem**: Could not find `Create_df.py` when searching for "create dataframe"

**Solution**: Added intelligent text normalization and abbreviation expansion

#### New Capabilities

✅ **Handles abbreviations**: `df` → `dataframe`, `ml` → `machine learning`, etc.
✅ **Normalizes text**: `Create_df` → `create dataframe`
✅ **CamelCase support**: `DataFrame` → `data frame`
✅ **Snake_case support**: `create_df` → `create df`
✅ **60+ abbreviations**: Common data science and programming terms

#### Results

| Query | Script | Before | After |
|-------|--------|--------|-------|
| "create dataframe" | Create_df.py | 0-10% | **65%** ✅ |
| "df" | Create_df.py | ~40% | **100%** ✅ |
| "hello world" | hello_world.py | 60% | **100%** ✅ |
| "machine learning" | machine_learning_model.py | 50% | **96%** ✅ |

#### Code Changes

**File**: `script_agent.py`

Added three new methods:
1. `_normalize_text()` - Handles camelCase, snake_case, kebab-case
2. `_expand_abbreviations()` - 60+ abbreviation expansions
3. Enhanced `_calculate_relevance_score()` - Multi-variant matching

**Lines added**: ~175 lines of new intelligence

#### Testing

✅ All tests pass (5/5)
✅ Relevance scores improved across the board
✅ No breaking changes
✅ Backward compatible

#### Examples

```bash
# Now understands abbreviations
python script_agent.py "df" --auto
# Finds: Create_df.py (100% match)

# Handles underscores
python script_agent.py "create dataframe" --auto
# Finds: Create_df.py (65% match)

# Better overall matching
python script_agent.py "ml model" --auto
# Finds: machine_learning_model.py
```

See [IMPROVEMENTS.md](IMPROVEMENTS.md) for complete technical details.

---

## Version 1.1 - Default Search Path Update

**Date**: January 7, 2026

### 🎯 Major Change: Default Search Path

The Script Agent now includes a default search path, making it much easier to use!

#### What Changed

**Before:**
```bash
# Had to specify --search-paths every time (required parameter)
python script_agent.py "query" --search-paths C:\Scripts --auto
```

**After:**
```bash
# Now it's optional! Uses default if not specified
python script_agent.py "query" --auto
```

#### Default Search Path

The agent now automatically searches:
```
C:\Users\fwzen\Documents\03_Learning\LLM\Projects
```

This includes **all subdirectories** recursively.

#### Benefits

✅ **Faster to use** - No need to type long paths every time
✅ **More convenient** - Just type your query and go
✅ **Still flexible** - Can override with `--search-paths` when needed
✅ **Better UX** - Similar to tools like `git`, `npm`, etc.

### Changes Made

#### Code Changes

**File**: `script_agent.py`
- Added `DEFAULT_SEARCH_PATH` constant
- Changed `--search-paths` from required to optional parameter
- Set default value to `C:\Users\fwzen\Documents\03_Learning\LLM\Projects`

#### Documentation Updates

All documentation files updated to reflect the new default:

1. **00_START_HERE.md** - Main getting started guide
2. **README.md** - Full documentation
3. **QUICKSTART.md** - Quick start guide
4. **QUICK_REFERENCE.md** - Command reference
5. **GET_STARTED.md** - 2-minute guide
6. **INDEX.md** - Documentation index
7. **CONFIGURATION.md** - New file explaining configuration options

### Backward Compatibility

✅ **Fully backward compatible**

All existing commands still work:
```bash
# This still works exactly as before
python script_agent.py "query" --search-paths C:\Custom\Path --auto
```

### Usage Examples

#### Example 1: Simple Query (New Way)
```bash
python script_agent.py "hello world" --auto
```
Automatically searches default path.

#### Example 2: Interactive Mode (New Way)
```bash
python script_agent.py
```
Automatically searches default path, prompts for query.

#### Example 3: Custom Path (Old Way Still Works)
```bash
python script_agent.py "query" --search-paths C:\Other\Path --auto
```
Overrides default, searches custom path.

### How to Customize

To change the default search path, edit `script_agent.py`:

Find (around line 405):
```python
DEFAULT_SEARCH_PATH = r'C:\Users\fwzen\Documents\03_Learning\LLM\Projects'
```

Change to your preferred path:
```python
DEFAULT_SEARCH_PATH = r'C:\Your\Preferred\Path'
```

See [CONFIGURATION.md](CONFIGURATION.md) for detailed instructions.

### Testing

All tests pass with the new default:
```bash
python test_agent.py
# Output: Tests Passed: 5/5
```

Verified working:
- ✅ Default search path works
- ✅ Override with custom paths works
- ✅ Interactive mode works
- ✅ Auto-execute mode works
- ✅ Argument passing works
- ✅ Help command shows default path

### Migration Guide

**No migration needed!** This is a convenience enhancement.

If you have scripts or shortcuts that use the old syntax:
```bash
python script_agent.py "query" --search-paths C:\Scripts --auto
```

They will continue to work without any changes.

You can optionally simplify them to:
```bash
python script_agent.py "query" --auto
```

(if the scripts are in the default path)

### Performance Impact

**None.** The indexing performance is identical whether using the default path or custom paths.

If you have many scripts, initial indexing may take a few seconds (same as before).

### Future Enhancements

Potential improvements for future versions:
- Cache the script index for faster startup
- Support for configuration file (`.script-agent-config`)
- Environment variable for default path
- Per-directory configuration

---

## Version 1.0 - Initial Release

**Date**: January 7, 2026

### Features

- ✅ Intelligent script search using natural language
- ✅ Python script execution
- ✅ R script execution
- ✅ Relevance-based ranking
- ✅ Auto-execute mode
- ✅ Interactive mode
- ✅ Argument passing to scripts
- ✅ Multi-directory search
- ✅ Windows compatibility
- ✅ Zero external dependencies
- ✅ Comprehensive documentation
- ✅ Full test suite

### Files Created

- `script_agent.py` - Main implementation
- `test_agent.py` - Test suite
- `example_usage.py` - Usage examples
- Documentation files (README, guides, etc.)
- Example scripts for testing

---

**For full documentation, see [INDEX.md](INDEX.md)**

