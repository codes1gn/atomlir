#!/usr/bin/env python3
"""AtomIR FileCheck tool for test validation"""

import sys
import argparse
import re
from typing import List, Optional


class CheckPattern:
    """Represents a FileCheck pattern"""
    
    def __init__(self, pattern_type: str, pattern: str, line_num: int):
        self.pattern_type = pattern_type  # CHECK, CHECK-NEXT, CHECK-NOT, CHECK-LABEL
        self.pattern = pattern
        self.line_num = line_num
        self.regex = re.compile(pattern)


def parse_check_patterns(test_file: str) -> List[CheckPattern]:
    """Parse CHECK patterns from test file"""
    patterns = []
    
    with open(test_file, 'r') as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            
            # Look for CHECK patterns in comments
            if '// CHECK:' in line:
                pattern = line.split('// CHECK:', 1)[1].strip()
                patterns.append(CheckPattern('CHECK', pattern, line_num))
            elif '// CHECK-NEXT:' in line:
                pattern = line.split('// CHECK-NEXT:', 1)[1].strip()
                patterns.append(CheckPattern('CHECK-NEXT', pattern, line_num))
            elif '// CHECK-NOT:' in line:
                pattern = line.split('// CHECK-NOT:', 1)[1].strip()
                patterns.append(CheckPattern('CHECK-NOT', pattern, line_num))
            elif '// CHECK-LABEL:' in line:
                pattern = line.split('// CHECK-LABEL:', 1)[1].strip()
                patterns.append(CheckPattern('CHECK-LABEL', pattern, line_num))
    
    return patterns


def check_file(input_text: str, patterns: List[CheckPattern]) -> bool:
    """Check input text against patterns"""
    lines = input_text.strip().split('\n')
    current_line = 0
    
    for pattern in patterns:
        if pattern.pattern_type == 'CHECK':
            # Find pattern starting from current line
            found = False
            for i in range(current_line, len(lines)):
                if pattern.regex.search(lines[i]):
                    current_line = i + 1
                    found = True
                    break
            
            if not found:
                print(f"Error: Pattern not found at line {pattern.line_num}: {pattern.pattern}")
                return False
                
        elif pattern.pattern_type == 'CHECK-NEXT':
            # Pattern must match the very next line
            if current_line >= len(lines) or not pattern.regex.search(lines[current_line]):
                print(f"Error: CHECK-NEXT pattern not found at line {pattern.line_num}: {pattern.pattern}")
                return False
            current_line += 1
            
        elif pattern.pattern_type == 'CHECK-NOT':
            # Pattern must not appear before next CHECK
            # For simplicity, check remaining lines
            for i in range(current_line, len(lines)):
                if pattern.regex.search(lines[i]):
                    print(f"Error: CHECK-NOT pattern found at line {pattern.line_num}: {pattern.pattern}")
                    return False
                    
        elif pattern.pattern_type == 'CHECK-LABEL':
            # Reset search scope and find label
            found = False
            for i in range(len(lines)):
                if pattern.regex.search(lines[i]):
                    current_line = i + 1
                    found = True
                    break
            
            if not found:
                print(f"Error: CHECK-LABEL pattern not found at line {pattern.line_num}: {pattern.pattern}")
                return False
    
    return True


def main():
    parser = argparse.ArgumentParser(description="AtomIR FileCheck tool")
    parser.add_argument("test_file", help="Test file with CHECK patterns")
    parser.add_argument("input_file", nargs='?', help="Input file to check (default: stdin)")
    
    args = parser.parse_args()
    
    # Parse patterns from test file
    try:
        patterns = parse_check_patterns(args.test_file)
    except IOError as e:
        print(f"Error: Cannot read test file '{args.test_file}': {e}")
        sys.exit(1)
    
    # Read input to check
    if args.input_file:
        try:
            with open(args.input_file, 'r') as f:
                input_text = f.read()
        except IOError as e:
            print(f"Error: Cannot read input file '{args.input_file}': {e}")
            sys.exit(1)
    else:
        input_text = sys.stdin.read()
    
    # Run checks
    if check_file(input_text, patterns):
        print("All checks passed")
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()