"""
Script Agent - An intelligent agent that finds and executes Python or R scripts
based on natural language user requests.
"""

import os
import subprocess
import sys
from pathlib import Path
from typing import List, Dict, Optional, Tuple
import json
import re

# Handle Windows console encoding
if sys.platform == 'win32':
    try:
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
    except:
        pass


class ScriptAgent:
    """
    An agent that can search for and execute Python or R scripts based on user requests.
    """
    
    def __init__(self, search_paths: List[str], openai_api_key: Optional[str] = None):
        """
        Initialize the Script Agent.
        
        Args:
            search_paths: List of directory paths to search for scripts
            openai_api_key: Optional OpenAI API key for enhanced semantic search
        """
        self.search_paths = [Path(p).resolve() for p in search_paths]
        self.openai_api_key = openai_api_key
        self.script_cache = {}
        self._build_script_index()
        
    def _build_script_index(self):
        """Build an index of all available scripts in the search paths."""
        print("🔍 Indexing scripts...")
        self.script_cache = {
            'python': [],
            'r': []
        }
        
        for search_path in self.search_paths:
            if not search_path.exists():
                print(f"⚠️  Warning: Path does not exist: {search_path}")
                continue
                
            # Find Python scripts
            for py_file in search_path.rglob('*.py'):
                self.script_cache['python'].append({
                    'path': py_file,
                    'name': py_file.stem,
                    'full_name': py_file.name,
                    'metadata': self._extract_metadata(py_file)
                })
            
            # Find R scripts
            for r_file in search_path.rglob('*.R'):
                self.script_cache['r'].append({
                    'path': r_file,
                    'name': r_file.stem,
                    'full_name': r_file.name,
                    'metadata': self._extract_metadata(r_file)
                })
            
            for r_file in search_path.rglob('*.r'):
                self.script_cache['r'].append({
                    'path': r_file,
                    'name': r_file.stem,
                    'full_name': r_file.name,
                    'metadata': self._extract_metadata(r_file)
                })
        
        total_scripts = len(self.script_cache['python']) + len(self.script_cache['r'])
        print(f"✅ Found {len(self.script_cache['python'])} Python scripts")
        print(f"✅ Found {len(self.script_cache['r'])} R scripts")
        print(f"📊 Total: {total_scripts} scripts indexed\n")
    
    def _extract_metadata(self, script_path: Path) -> Dict:
        """
        Extract metadata from a script file (docstring, comments, etc.).
        
        Args:
            script_path: Path to the script file
            
        Returns:
            Dictionary containing script metadata
        """
        metadata = {
            'description': '',
            'keywords': [],
            'usage': '',
            'content_preview': ''
        }
        
        try:
            with open(script_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                metadata['content_preview'] = content[:1000]  # First 1000 chars
                
                # Extract Python docstrings
                if script_path.suffix == '.py':
                    docstring_match = re.search(r'"""(.*?)"""', content, re.DOTALL)
                    if not docstring_match:
                        docstring_match = re.search(r"'''(.*?)'''", content, re.DOTALL)
                    
                    if docstring_match:
                        metadata['description'] = docstring_match.group(1).strip()
                
                # Extract R comments
                elif script_path.suffix.lower() in ['.r']:
                    # Look for comment block at the beginning
                    lines = content.split('\n')
                    comment_lines = []
                    for line in lines[:20]:  # Check first 20 lines
                        if line.strip().startswith('#'):
                            comment_lines.append(line.strip().lstrip('#').strip())
                        elif line.strip() and comment_lines:
                            break
                    metadata['description'] = ' '.join(comment_lines)
                
                # Extract keywords from content
                words = re.findall(r'\b[a-z_][a-z0-9_]{2,}\b', content.lower())
                common_words = {'the', 'and', 'for', 'import', 'from', 'def', 'class', 
                               'return', 'if', 'else', 'elif', 'print', 'str', 'int', 
                               'true', 'false', 'none', 'self', 'this'}
                metadata['keywords'] = list(set([w for w in words if w not in common_words]))[:20]
                
        except Exception as e:
            print(f"⚠️  Warning: Could not read metadata from {script_path}: {e}")
        
        return metadata
    
    def _normalize_text(self, text: str) -> str:
        """
        Normalize text for better matching (handle camelCase, snake_case, abbreviations).
        
        Args:
            text: Text to normalize
            
        Returns:
            Normalized text
        """
        # Split camelCase: "DataFrame" -> "data frame"
        text = re.sub(r'([a-z])([A-Z])', r'\1 \2', text)
        # Replace underscores with spaces: "create_df" -> "create df"
        text = text.replace('_', ' ')
        # Replace hyphens with spaces
        text = text.replace('-', ' ')
        return text.lower()
    
    def _expand_abbreviations(self, text: str) -> str:
        """
        Expand common abbreviations for better matching.
        
        Args:
            text: Text containing abbreviations
            
        Returns:
            Text with expanded abbreviations
        """
        # Common abbreviations in data science and programming
        abbreviations = {
            'df': 'dataframe',
            'db': 'database',
            'ml': 'machine learning',
            'nn': 'neural network',
            'dl': 'deep learning',
            'api': 'application programming interface',
            'csv': 'comma separated values',
            'json': 'javascript object notation',
            'xml': 'extensible markup language',
            'html': 'hypertext markup language',
            'sql': 'structured query language',
            'crud': 'create read update delete',
            'etl': 'extract transform load',
            'viz': 'visualization',
            'auth': 'authentication',
            'config': 'configuration',
            'init': 'initialize',
            'util': 'utility',
            'lib': 'library',
            'pkg': 'package',
            'img': 'image',
            'pic': 'picture',
            'doc': 'document',
            'calc': 'calculate',
            'gen': 'generate',
            'proc': 'process',
            'temp': 'temporary',
            'num': 'number',
            'str': 'string',
            'arr': 'array',
            'obj': 'object',
            'func': 'function',
            'var': 'variable',
            'param': 'parameter',
            'arg': 'argument',
            'ret': 'return',
            'req': 'request',
            'res': 'response',
            'err': 'error',
            'msg': 'message',
            'pwd': 'password',
            'usr': 'user',
            'admin': 'administrator',
            'dev': 'development',
            'prod': 'production',
            'test': 'testing',
            'auto': 'automatic',
            'sync': 'synchronize',
            'async': 'asynchronous',
            'conn': 'connection',
            'info': 'information',
            'stats': 'statistics',
            'avg': 'average',
            'max': 'maximum',
            'min': 'minimum',
            'std': 'standard',
            'val': 'value',
            'idx': 'index',
        }
        
        words = text.lower().split()
        expanded_words = []
        for word in words:
            if word in abbreviations:
                expanded_words.append(abbreviations[word])
            else:
                expanded_words.append(word)
        
        return ' '.join(expanded_words)
    
    def _get_synonyms_and_related(self, word: str) -> set:
        """
        Get synonyms and related terms for better matching.
        
        Args:
            word: Word to get synonyms for
            
        Returns:
            Set of synonyms and related terms
        """
        # Synonym/related term mappings
        synonyms = {
            # Analysis-related
            'analysis': {'analyze', 'analysis', 'analyzing', 'analyze', 'extract', 'extraction', 'extracting', 
                        'process', 'processing', 'examine', 'examination', 'investigate', 'investigation'},
            'analyze': {'analyze', 'analysis', 'analyzing', 'extract', 'extraction', 'extracting', 
                       'process', 'processing', 'examine', 'examination', 'investigate', 'investigation'},
            'extract': {'extract', 'extraction', 'extracting', 'analyze', 'analysis', 'analyzing',
                       'process', 'processing', 'get', 'fetch', 'retrieve', 'retrieval'},
            
            # Price-related
            'price': {'price', 'prices', 'pricing', 'cost', 'costs', 'value', 'values', 'rate', 'rates'},
            'prices': {'price', 'prices', 'pricing', 'cost', 'costs', 'value', 'values', 'rate', 'rates'},
            'stock': {'stock', 'stocks', 'equity', 'equities', 'share', 'shares', 'security', 'securities',
                     'market', 'trading', 'financial'},
            'stocks': {'stock', 'stocks', 'equity', 'equities', 'share', 'shares', 'security', 'securities',
                      'market', 'trading', 'financial'},
            
            # Data-related
            'data': {'data', 'dataset', 'datasets', 'information', 'info'},
            'create': {'create', 'generating', 'generate', 'make', 'build', 'construct'},
            'generate': {'create', 'generating', 'generate', 'make', 'build', 'construct'},
        }
        
        word_lower = word.lower()
        if word_lower in synonyms:
            return synonyms[word_lower]
        else:
            # Handle simple pluralization
            if word_lower.endswith('s') and len(word_lower) > 1:
                singular = word_lower[:-1]
                if singular in synonyms:
                    return synonyms[singular] | {word_lower}
            elif word_lower + 's' in synonyms:
                return synonyms[word_lower + 's'] | {word_lower}
            
            return {word_lower}
    
    def _calculate_relevance_score(self, user_request: str, script_info: Dict) -> float:
        """
        Calculate a relevance score for a script based on the user request.
        
        Args:
            user_request: User's natural language request
            script_info: Dictionary containing script information
            
        Returns:
            Relevance score (0-100)
        """
        score = 0.0
        
        # Normalize and expand the request
        request_lower = user_request.lower()
        request_normalized = self._normalize_text(request_lower)
        request_expanded = self._expand_abbreviations(request_normalized)
        
        # Get all variations of request words
        request_words = set(re.findall(r'\b\w+\b', request_lower))
        request_words_normalized = set(re.findall(r'\b\w+\b', request_normalized))
        request_words_expanded = set(re.findall(r'\b\w+\b', request_expanded))
        
        # Get synonyms and related terms for all request words
        all_request_variants = set(request_words)
        for word in request_words:
            all_request_variants |= self._get_synonyms_and_related(word)
        all_request_variants |= request_words_normalized | request_words_expanded
        
        # Normalize script name
        script_name = script_info['name']
        script_name_normalized = self._normalize_text(script_name)
        script_name_expanded = self._expand_abbreviations(script_name_normalized)
        
        # Get all variations of script name words
        name_words = set(re.findall(r'\b\w+\b', script_name.lower()))
        name_words_normalized = set(re.findall(r'\b\w+\b', script_name_normalized))
        name_words_expanded = set(re.findall(r'\b\w+\b', script_name_expanded))
        
        # Get synonyms for script name words
        all_name_variants = set(name_words)
        for word in name_words:
            all_name_variants |= self._get_synonyms_and_related(word)
        all_name_variants |= name_words_normalized | name_words_expanded
        
        # Calculate name overlap with synonyms and variations
        # Count exact matches, normalized matches, and synonym matches
        exact_matches = len(request_words & name_words)
        normalized_matches = len(request_words_normalized & name_words_normalized)
        expanded_matches = len(request_words_expanded & name_words_expanded)
        synonym_matches = len((all_request_variants & all_name_variants) - (request_words & name_words))
        
        # Calculate match score with weighted contributions
        total_possible = max(len(request_words), 1)
        
        # Calculate individual match scores
        exact_score = (exact_matches * 1.0) / total_possible
        normalized_score = (normalized_matches * 0.95) / total_possible
        expanded_score = (expanded_matches * 0.9) / total_possible
        synonym_score = (synonym_matches * 0.85) / total_possible  # Increased synonym weight
        
        # Count unique matched terms (considering synonyms)
        matched_terms = set()
        # Add exact matches
        matched_terms.update(request_words & name_words)
        # Add normalized matches
        matched_terms.update(request_words_normalized & name_words_normalized)
        # Add expanded matches
        matched_terms.update(request_words_expanded & name_words_expanded)
        # Add synonym matches (find which request terms have synonym matches)
        for req_word in request_words:
            req_synonyms = self._get_synonyms_and_related(req_word)
            if req_synonyms & all_name_variants:
                matched_terms.add(req_word)
        
        # Give significant bonus when multiple key terms match in the name
        unique_matches = len(matched_terms)
        match_ratio = unique_matches / total_possible
        
        # Base score from name matching (50% weight - increased from 40%)
        if unique_matches > 0:
            # Weighted average of match types
            base_match_score = max(exact_score, normalized_score, expanded_score, synonym_score)
            
            # Significant bonus for matching multiple terms in the name
            # If 2+ terms match, give extra boost (this helps Extract_stock_prices match stock + price + analysis)
            if unique_matches >= 2:
                coverage_bonus = 1.0 + (0.5 * min(match_ratio, 1.0))  # Up to 50% bonus
            elif unique_matches == 1 and match_ratio >= 0.5:
                coverage_bonus = 1.0 + (0.2 * match_ratio)  # Smaller bonus for single match
            else:
                coverage_bonus = 1.0
            
            # Extra boost if script name matches ALL query terms (perfect match)
            if match_ratio >= 0.75:  # Matches 75%+ of terms
                coverage_bonus *= 1.3
            
            score += 50 * base_match_score * coverage_bonus
        
        # Check description with synonyms and expansion
        if script_info['metadata']['description']:
            desc_lower = script_info['metadata']['description'].lower()
            desc_normalized = self._normalize_text(desc_lower)
            desc_expanded = self._expand_abbreviations(desc_normalized)
            
            desc_words = set(re.findall(r'\b\w+\b', desc_lower))
            desc_words_normalized = set(re.findall(r'\b\w+\b', desc_normalized))
            desc_words_expanded = set(re.findall(r'\b\w+\b', desc_expanded))
            
            # Get synonyms for description words
            all_desc_variants = set(desc_words)
            for word in desc_words:
                all_desc_variants |= self._get_synonyms_and_related(word)
            all_desc_variants |= desc_words_normalized | desc_words_expanded
            
            desc_overlap = len(all_request_variants & all_desc_variants)
            if desc_overlap > 0:
                desc_match_ratio = desc_overlap / max(len(request_words), 1)
                score += 25 * min(desc_match_ratio, 1.0)  # Reduced from 30% since name is now 50%
        
        # Check keywords with synonyms and expansion
        keyword_words = set(script_info['metadata']['keywords'])
        keyword_words_normalized = set()
        all_keyword_variants = set(keyword_words)
        for kw in keyword_words:
            kw_normalized = self._normalize_text(kw)
            keyword_words_normalized.update(re.findall(r'\b\w+\b', kw_normalized))
            # Get synonyms for each keyword
            for word in re.findall(r'\b\w+\b', kw.lower()):
                all_keyword_variants |= self._get_synonyms_and_related(word)
        all_keyword_variants |= keyword_words | keyword_words_normalized
        
        keyword_overlap = len(all_request_variants & all_keyword_variants)
        if keyword_overlap > 0:
            keyword_match_ratio = keyword_overlap / max(len(request_words), 1)
            score += 15 * min(keyword_match_ratio, 1.0)  # Reduced from 20% since name is now 50%
        
        # Check content preview with synonyms and expansion
        content_lower = script_info['metadata']['content_preview'].lower()
        content_normalized = self._normalize_text(content_lower)
        content_words = set(re.findall(r'\b\w+\b', content_lower))
        content_words_normalized = set(re.findall(r'\b\w+\b', content_normalized))
        
        # Get synonyms for content words (limit to avoid performance issues)
        all_content_variants = set(content_words)
        for word in list(content_words)[:50]:  # Limit to first 50 words
            all_content_variants |= self._get_synonyms_and_related(word)
        all_content_variants |= content_words_normalized
        
        content_overlap = len(all_request_variants & all_content_variants)
        if content_overlap > 0:
            content_match_ratio = content_overlap / max(len(request_words), 1)
            score += 10 * min(content_match_ratio, 1.0)
        
        return min(score, 100)
    
    def search_scripts(self, user_request: str, top_k: int = 5) -> List[Tuple[Dict, float]]:
        """
        Search for scripts matching the user request.
        
        Args:
            user_request: User's natural language request
            top_k: Number of top results to return
            
        Returns:
            List of tuples (script_info, relevance_score)
        """
        all_scripts = self.script_cache['python'] + self.script_cache['r']
        
        if not all_scripts:
            return []
        
        # Calculate relevance scores
        scored_scripts = []
        for script_info in all_scripts:
            score = self._calculate_relevance_score(user_request, script_info)
            if score > 0:
                scored_scripts.append((script_info, score))
        
        # Sort by score (descending)
        scored_scripts.sort(key=lambda x: x[1], reverse=True)
        
        return scored_scripts[:top_k]
    
    def _execute_python_script(self, script_path: Path, args: List[str] = None) -> subprocess.CompletedProcess:
        """
        Execute a Python script.
        
        Args:
            script_path: Path to the Python script
            args: Optional command-line arguments
            
        Returns:
            CompletedProcess object
        """
        cmd = [sys.executable, str(script_path)]
        if args:
            cmd.extend(args)
        
        print(f"🐍 Executing Python script: {script_path.name}")
        print(f"   Command: {' '.join(cmd)}\n")
        
        return subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            cwd=script_path.parent
        )
    
    def _execute_r_script(self, script_path: Path, args: List[str] = None) -> subprocess.CompletedProcess:
        """
        Execute an R script.
        
        Args:
            script_path: Path to the R script
            args: Optional command-line arguments
            
        Returns:
            CompletedProcess object
        """
        # Try Rscript first, then R
        r_executable = 'Rscript'
        
        cmd = [r_executable, str(script_path)]
        if args:
            cmd.extend(args)
        
        print(f"📊 Executing R script: {script_path.name}")
        print(f"   Command: {' '.join(cmd)}\n")
        
        try:
            return subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                cwd=script_path.parent
            )
        except FileNotFoundError:
            print("❌ Error: Rscript not found. Please install R and ensure it's in your PATH.")
            return subprocess.CompletedProcess(cmd, 1, '', 'Rscript not found')
    
    def execute_script(self, script_path: Path, args: List[str] = None) -> subprocess.CompletedProcess:
        """
        Execute a script (Python or R).
        
        Args:
            script_path: Path to the script
            args: Optional command-line arguments
            
        Returns:
            CompletedProcess object
        """
        if script_path.suffix == '.py':
            return self._execute_python_script(script_path, args)
        elif script_path.suffix.lower() in ['.r']:
            return self._execute_r_script(script_path, args)
        else:
            raise ValueError(f"Unsupported script type: {script_path.suffix}")
    
    def run(self, user_request: str, args: List[str] = None, auto_execute: bool = True) -> Optional[subprocess.CompletedProcess]:
        """
        Main method to search for and execute a script based on user request.
        
        Args:
            user_request: User's natural language request
            args: Optional command-line arguments for the script
            auto_execute: If True, automatically execute the best match (default: True)
            
        Returns:
            CompletedProcess object if script was executed, None otherwise
        """
        print(f"🤖 Agent received request: '{user_request}'\n")
        
        # Search for matching scripts - only get the top match
        results = self.search_scripts(user_request, top_k=1)
        
        if not results:
            print("❌ No matching scripts found.")
            return None
        
        # Get the top matching script
        script_info, score = results[0]
        
        # Display only the top match
        print(f"🔍 Best match: [{score:.1f}%] {script_info['path']}")
        if script_info['metadata']['description']:
            desc = script_info['metadata']['description'][:150]
            print(f"   {desc}{'...' if len(script_info['metadata']['description']) > 150 else ''}")
        print()
        
        # Always execute the best match without asking for confirmation
        selected_script = script_info
        print(f"✅ Executing: {selected_script['path'].name}\n")
        
        # Execute the selected script
        print("=" * 60)
        result = self.execute_script(selected_script['path'], args)
        print("=" * 60)
        
        # Display results
        if result.returncode == 0:
            print("\n✅ Script executed successfully!")
        else:
            print(f"\n❌ Script failed with exit code {result.returncode}")
        
        if result.stdout:
            print("\n📤 STDOUT:")
            print(result.stdout)
        
        if result.stderr:
            print("\n📤 STDERR:")
            print(result.stderr)
        
        return result


def main():
    """Main entry point for the script agent."""
    import argparse
    
    # Default search path
    DEFAULT_SEARCH_PATH = r'C:\Users\fwzen\Documents\03_Learning\LLM\Projects'
    
    parser = argparse.ArgumentParser(
        description="Script Agent - Find and execute Python or R scripts using natural language"
    )
    parser.add_argument(
        'request',
        nargs='?',
        help='Natural language request describing what script you want to run'
    )
    parser.add_argument(
        '--search-paths',
        '-s',
        nargs='+',
        required=False,
        default=[DEFAULT_SEARCH_PATH],
        help=f'Directories to search for scripts (default: {DEFAULT_SEARCH_PATH})'
    )
    parser.add_argument(
        '--args',
        '-a',
        nargs='+',
        help='Arguments to pass to the script'
    )
    parser.add_argument(
        '--auto',
        action='store_true',
        help='(Deprecated: auto-execute is now always enabled) Automatically execute the best match'
    )
    parser.add_argument(
        '--rebuild-index',
        action='store_true',
        help='Force rebuild the script index'
    )
    
    args = parser.parse_args()
    
    # Create agent
    agent = ScriptAgent(search_paths=args.search_paths)
    
    # Get request from user if not provided
    if not args.request:
        print("🤖 Script Agent - Interactive Mode")
        print("=" * 60)
        try:
            request = input("\nWhat script would you like to run? ").strip()
            if not request:
                print("❌ No request provided.")
                return
        except KeyboardInterrupt:
            print("\n❌ Cancelled.")
            return
    else:
        request = args.request
    
    # Run agent (always auto-executes the top match)
    agent.run(request, args=args.args, auto_execute=True)


if __name__ == '__main__':
    main()

