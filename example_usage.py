"""
Example Usage of Script Agent
Demonstrates how to use the Script Agent programmatically.
"""

from script_agent import ScriptAgent
from pathlib import Path


def example_1_basic_search():
    """Example 1: Basic script search."""
    print("=" * 60)
    print("EXAMPLE 1: Basic Script Search")
    print("=" * 60)
    
    # Initialize agent with search path
    agent = ScriptAgent(search_paths=['./example_scripts'])
    
    # Search for scripts
    print("\n🔍 Searching for 'data analysis' scripts...\n")
    results = agent.search_scripts("data analysis", top_k=3)
    
    for idx, (script_info, score) in enumerate(results, 1):
        print(f"{idx}. [{score:.1f}%] {script_info['name']}")
        print(f"   Path: {script_info['path']}")
        if script_info['metadata']['description']:
            print(f"   Description: {script_info['metadata']['description'][:100]}")
        print()


def example_2_execute_script():
    """Example 2: Search and execute a script."""
    print("\n" + "=" * 60)
    print("EXAMPLE 2: Search and Execute Script")
    print("=" * 60)
    
    # Initialize agent
    agent = ScriptAgent(search_paths=['./example_scripts'])
    
    # Find and execute a hello world script
    print("\n🔍 Searching for 'hello world' script...\n")
    results = agent.search_scripts("hello world", top_k=1)
    
    if results:
        script_info, score = results[0]
        print(f"✅ Found: {script_info['name']} (relevance: {score:.1f}%)\n")
        
        # Execute the script
        result = agent.execute_script(script_info['path'], args=['example', 'arguments'])
        
        if result.returncode == 0:
            print("\n✅ Script executed successfully!")
        else:
            print(f"\n❌ Script failed with exit code {result.returncode}")


def example_3_multiple_search_paths():
    """Example 3: Search across multiple directories."""
    print("\n" + "=" * 60)
    print("EXAMPLE 3: Multiple Search Paths")
    print("=" * 60)
    
    # You can specify multiple directories to search
    # For this example, we'll just use the example_scripts directory multiple times
    agent = ScriptAgent(search_paths=['./example_scripts'])
    
    print("\n🔍 Searching for 'machine learning' scripts...\n")
    results = agent.search_scripts("machine learning classification model", top_k=5)
    
    print(f"Found {len(results)} matching scripts:")
    for idx, (script_info, score) in enumerate(results, 1):
        print(f"\n{idx}. [{score:.1f}%] {script_info['full_name']}")
        print(f"   Location: {script_info['path'].parent}")


def example_4_filter_by_type():
    """Example 4: Working with specific script types."""
    print("\n" + "=" * 60)
    print("EXAMPLE 4: Filter by Script Type")
    print("=" * 60)
    
    agent = ScriptAgent(search_paths=['./example_scripts'])
    
    # Access Python scripts only
    print(f"\n🐍 Python scripts found: {len(agent.script_cache['python'])}")
    for script in agent.script_cache['python']:
        print(f"   - {script['name']}")
    
    # Access R scripts only
    print(f"\n📊 R scripts found: {len(agent.script_cache['r'])}")
    for script in agent.script_cache['r']:
        print(f"   - {script['name']}")


def main():
    """Run all examples."""
    print("\n" + "🤖 Script Agent - Usage Examples\n")
    
    # Check if example_scripts directory exists
    if not Path('./example_scripts').exists():
        print("❌ Error: example_scripts directory not found!")
        print("Please ensure you're running this from the project root directory.")
        return
    
    try:
        example_1_basic_search()
        example_2_execute_script()
        example_3_multiple_search_paths()
        example_4_filter_by_type()
        
        print("\n" + "=" * 60)
        print("✅ All examples completed!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ Error running examples: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()

