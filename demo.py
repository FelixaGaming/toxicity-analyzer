#!/usr/bin/env python3
import sys
import time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from app_enhanced import ToxicityAnalyzer

class Colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    END = '\033[0m'

def severity_color(level):
    colors = {0: Colors.GREEN, 1: Colors.YELLOW, 2: Colors.YELLOW, 3: Colors.RED}
    names = {0: 'Clean', 1: 'Low', 2: 'Medium', 3: 'High'}
    return f"{colors.get(level, Colors.END)}{names.get(level, 'Unknown')}{Colors.END}"

def main():
    print(f"\n{Colors.BOLD}🎯 TOXICITY ANALYZER - DEMO{Colors.END}\n")
    
    analyzer = ToxicityAnalyzer()
    
    test_comments = [
        ("alice", "This is amazing! Great work!"),
        ("bob", "You're so dumb, this makes no sense"),
        ("charlie", "I disagree with your approach"),
        ("diana", "Go kill yourself!!!"),
        ("eve", "Interesting perspective"),
    ]
    
    print(f"{Colors.BOLD}Testing {len(test_comments)} comments:{Colors.END}\n")
    
    for user, comment in test_comments:
        result = analyzer.classify_sentence(comment)
        severity = result['Severity']
        attributes = result['Specific_Attributes']
        
        print(f"User: {user}")
        print(f"Comment: \"{comment}\"")
        print(f"Severity: {severity_color(severity)}")
        print(f"Attributes: {attributes}\n")
    
    print(f"{Colors.BOLD}✓ Demo complete!{Colors.END}\n")

if __name__ == "__main__":
    main()
