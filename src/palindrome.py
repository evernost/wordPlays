# -*- coding: utf-8 -*-
# =============================================================================
# Project       : wordPlays
# Module name   : -
# File name     : palindrome.py
# File type     : Python script (Python 3)
# Purpose       : palindrome generator
# Author        : QuBi (nitrogenium@outlook.fr)
# Creation date : Monday, 30 March 2026
# -----------------------------------------------------------------------------
# Best viewed with space indentation (2 spaces)
# =============================================================================

# =============================================================================
# EXTERNALS
# =============================================================================
# Project libraries
# None.

# Standard libraries
import argparse
import re
import unicodedata



# =============================================================================
# CONSTANTS
# =============================================================================
# None.



# =============================================================================
# MAIN CLASS
# =============================================================================

def main() :
    
    parser = argparse.ArgumentParser(description = "Generates a palindrome.")
    parser.add_argument(
        "--seed", 
        type    = str,
        default = "",
        help    = "Indicate what the palindrome should start with."
    )

    parser.add_argument(
        "--lang",
        type    = str,
        default = "en",
        help    = "Language (default: en)"
    )

    args = parser.parse_args()

    print(f"Seed: '{args.seed}'")
    print(f"Lang: {args.lang}")




def normaliseString(s: str) -> str :
    
    # Decompose accented characters (é -> e + combining accent), then drop the accent marks
    nfkd = unicodedata.normalize("NFKD", s)
    without_accents = "".join(c for c in nfkd if not unicodedata.combining(c))
    
    # Keep only a-z letters
    return re.sub(r"[^a-z]", "", without_accents.lower())



# =============================================================================
# UNIT TESTS
# =============================================================================
if (__name__ == "__main__") :
    main()

