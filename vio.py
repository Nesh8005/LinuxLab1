"""
StrictCode Violation Test Suite
===============================

This file contains intentional violations of StrictCode rules (AST001-AST004)
to verify the scanner's detection capabilities.

Violations Included:
- AST001: Missing docstrings.
- AST002: Missing try-except blocks.
- AST003: Cyclomatic complexity > 10.
- AST004: Silent failure (pass in except block).
"""

import os  # Standard import (Safe)
# import requests # Uncommenting this would trigger DEP001 if 'requests' isn't in the whitelist

def function_without_docstring():
    # Violation: AST001 (No Docstring)
    # Violation: AST002 (No Try/Except)
    print("This function has no docstring and no error handling.")

def complex_function(x):
    """
    Function with high cyclomatic complexity.
    Violation: AST003 (Complexity > 10)
    """
    try:
        if x > 0:
            if x % 2 == 0:
                print("Even positive")
            elif x % 3 == 0:
                print("Divisible by 3")
            elif x % 5 == 0:
                print("Divisible by 5")
            else:
                print("Other positive")
        elif x < 0:
            if x % 2 == 0:
                print("Even negative")
            elif x % 3 == 0:
                print("Divisible by 3 negative") # 7
            else:
                print("Other negative")
        else:
            print("Zero")
        
        for i in range(5): # 8
            if i == 2: # 9
                continue
            if i == 4: # 10
                break
            
        while x < 100: # 11 (Violation)
            x += 10
            
    except Exception:
        # Violation: AST004 (The 'Pass' Trap)
        pass 

class SilentFailure:
    """Class with a silent failure method."""
    
    def fail_silently(self):
        """Method that swallows exceptions."""
        try:
            os.remove("non_existent_file.txt")
        except OSError:
            # Violation: AST004 (String literal is also a silent failure trap)
            "Ignore this error" 

def correct_function():
    """
    This function should PASS all AST checks.
    """
    try:
        print("Doing something safe.")
    except Exception as e:
        print(f"Logged error: {e}")
        raise

