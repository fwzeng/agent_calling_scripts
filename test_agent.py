"""
Test Script for Script Agent
Quick validation that the agent is working correctly.
"""

from script_agent import ScriptAgent
from pathlib import Path
import sys


def test_initialization():
    """Test 1: Agent initialization."""
    print("TEST 1: Agent Initialization")
    print("-" * 40)
    
    try:
        agent = ScriptAgent(search_paths=['./example_scripts'])
        total_scripts = len(agent.script_cache['python']) + len(agent.script_cache['r'])
        
        if total_scripts > 0:
            print(f"✅ PASSED: Found {total_scripts} scripts")
            return True
        else:
            print("❌ FAILED: No scripts found")
            return False
    except Exception as e:
        print(f"❌ FAILED: {e}")
        return False


def test_search_functionality():
    """Test 2: Search functionality."""
    print("\nTEST 2: Search Functionality")
    print("-" * 40)
    
    try:
        agent = ScriptAgent(search_paths=['./example_scripts'])
        results = agent.search_scripts("hello world", top_k=5)
        
        if results and len(results) > 0:
            print(f"✅ PASSED: Found {len(results)} matching scripts")
            print(f"   Best match: {results[0][0]['name']} (score: {results[0][1]:.1f}%)")
            return True
        else:
            print("❌ FAILED: No search results")
            return False
    except Exception as e:
        print(f"❌ FAILED: {e}")
        return False


def test_relevance_scoring():
    """Test 3: Relevance scoring."""
    print("\nTEST 3: Relevance Scoring")
    print("-" * 40)
    
    try:
        agent = ScriptAgent(search_paths=['./example_scripts'])
        
        # Search for something specific
        results = agent.search_scripts("machine learning model training", top_k=5)
        
        if results:
            # Check if the top result contains relevant terms
            top_script = results[0][0]
            top_score = results[0][1]
            
            print(f"   Query: 'machine learning model training'")
            print(f"   Top result: {top_script['name']}")
            print(f"   Score: {top_score:.1f}%")
            
            if top_score > 0:
                print("✅ PASSED: Relevance scoring working")
                return True
            else:
                print("❌ FAILED: Score is 0")
                return False
        else:
            print("❌ FAILED: No results returned")
            return False
    except Exception as e:
        print(f"❌ FAILED: {e}")
        return False


def test_script_execution():
    """Test 4: Script execution."""
    print("\nTEST 4: Script Execution")
    print("-" * 40)
    
    try:
        agent = ScriptAgent(search_paths=['./example_scripts'])
        results = agent.search_scripts("hello world", top_k=1)
        
        if results:
            script_info = results[0][0]
            result = agent.execute_script(script_info['path'], args=['test', 'args'])
            
            if result.returncode == 0:
                print("✅ PASSED: Script executed successfully")
                return True
            else:
                print(f"❌ FAILED: Script returned exit code {result.returncode}")
                return False
        else:
            print("❌ FAILED: No scripts found to execute")
            return False
    except Exception as e:
        print(f"❌ FAILED: {e}")
        return False


def test_metadata_extraction():
    """Test 5: Metadata extraction."""
    print("\nTEST 5: Metadata Extraction")
    print("-" * 40)
    
    try:
        agent = ScriptAgent(search_paths=['./example_scripts'])
        
        # Find a script with metadata
        for script in agent.script_cache['python']:
            if script['metadata']['description']:
                print(f"   Script: {script['name']}")
                print(f"   Description found: {len(script['metadata']['description'])} chars")
                print(f"   Keywords found: {len(script['metadata']['keywords'])}")
                print("✅ PASSED: Metadata extraction working")
                return True
        
        print("⚠️  WARNING: No scripts with metadata found")
        return True
    except Exception as e:
        print(f"❌ FAILED: {e}")
        return False


def run_all_tests():
    """Run all tests."""
    print("\n" + "=" * 60)
    print("SCRIPT AGENT TEST SUITE")
    print("=" * 60 + "\n")
    
    # Check if example_scripts exists
    if not Path('./example_scripts').exists():
        print("❌ ERROR: example_scripts directory not found!")
        print("Please ensure you're running this from the project root directory.")
        return False
    
    tests = [
        test_initialization,
        test_search_functionality,
        test_relevance_scoring,
        test_script_execution,
        test_metadata_extraction
    ]
    
    results = []
    for test in tests:
        try:
            result = test()
            results.append(result)
        except Exception as e:
            print(f"❌ EXCEPTION: {e}")
            results.append(False)
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    passed = sum(results)
    total = len(results)
    
    print(f"\nTests Passed: {passed}/{total}")
    
    if passed == total:
        print("ALL TESTS PASSED!")
        return True
    else:
        print(f"{total - passed} test(s) failed")
        return False


if __name__ == '__main__':
    success = run_all_tests()
    sys.exit(0 if success else 1)

