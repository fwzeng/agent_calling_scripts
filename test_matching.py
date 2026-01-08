from script_agent import ScriptAgent

agent = ScriptAgent(['C:/Users/fwzen/Documents/03_Learning/LLM/Projects'])
results = agent.search_scripts('stock price analysis', top_k=5)

print("Top 5 matches for 'stock price analysis':\n")
for i, (script_info, score) in enumerate(results, 1):
    print(f"{i}. [{score:.1f}%] {script_info['name']}")
    print(f"   Path: {script_info['path']}")
    print(f"   Description: {script_info['metadata']['description'][:150]}")
    print()

