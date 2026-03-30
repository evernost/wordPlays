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




# =============================================================================
# CONSTANTS
# =============================================================================
# None.



def main():
    parser = argparse.ArgumentParser(description = "Generates a palindrome.")

    parser.add_argument(
        "--start", 
        type    = str, 
        default = "", 
        help    = "Indicate what the string should start with."
    )

    parser.add_argument(
        "--lang", 
        type    = str, 
        default = "en", 
        help    = "Language (default: en)"
    )

    args = parser.parse_args()

    print(f"Seed: '{args.start}'")
    print(f"Lang: {args.lang}")



if (__name__ == "__main__") :
    main()

