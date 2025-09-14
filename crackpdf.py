#!/usr/bin/env python3
"""
PDF Password Cracker - Educational Tool

This script implements a brute-force password cracking tool for password-protected PDF files.
It is intended for educational purposes and ethical security research only.

Author: Educational Project
License: Educational Use Only
"""

import PyPDF2
import itertools
import os
import sys
import time
from pathlib import Path


def brute_force_pdf_password(file_path, max_length=5, charset='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'):
    """
    Attempt to crack a PDF password using brute force method.
    
    Args:
        file_path (str): Path to the PDF file
        max_length (int): Maximum password length to try
        charset (str): Character set to use for password generation
    
    Returns:
        str or None: The password if found, None otherwise
    """
    # Validate file exists
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' not found.")
        return None
    
    # Validate file is a PDF
    if not file_path.lower().endswith('.pdf'):
        print(f"Error: '{file_path}' is not a PDF file.")
        return None
    
    print(f"Starting brute force attack on: {file_path}")
    print(f"Character set: {charset}")
    print(f"Maximum password length: {max_length}")
    print("-" * 50)
    
    try:
        with open(file_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            
            # Check if PDF is encrypted
            if not reader.is_encrypted:
                print("PDF is not encrypted. No password needed.")
                return ""
            
            total_attempts = 0
            start_time = time.time()
            
            for length in range(1, max_length + 1):
                print(f"Trying passwords of length {length}...")
                
                for attempt in itertools.product(charset, repeat=length):
                    password = ''.join(attempt)
                    total_attempts += 1
                    
                    try:
                        if reader.decrypt(password):
                            elapsed_time = time.time() - start_time
                            print(f"\n🎉 SUCCESS! Password found: '{password}'")
                            print(f"Total attempts: {total_attempts}")
                            print(f"Time elapsed: {elapsed_time:.2f} seconds")
                            return password
                    except Exception:
                        # Silently continue on decryption errors
                        pass
                    
                    # Progress indicator every 1000 attempts
                    if total_attempts % 1000 == 0:
                        elapsed_time = time.time() - start_time
                        print(f"Attempts: {total_attempts}, Current: {password}, Time: {elapsed_time:.1f}s")
            
            elapsed_time = time.time() - start_time
            print(f"\n❌ Password not found after {total_attempts} attempts.")
            print(f"Time elapsed: {elapsed_time:.2f} seconds")
            print("Consider increasing max_length or using a different character set.")
            
    except FileNotFoundError:
        print(f"Error: Could not open file '{file_path}'")
    except Exception as e:
        print(f"Error: {str(e)}")
    
    return None


def main():
    """Main function to run the PDF password cracker."""
    print("=" * 60)
    print("PDF Password Cracker - Educational Tool")
    print("⚠️  FOR EDUCATIONAL PURPOSES ONLY ⚠️")
    print("=" * 60)
    
    # Get file path from user input or use default
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
    else:
        file_path = input("Enter PDF file path: ").strip().strip('"')
    
    # Get maximum length from user input or use default
    try:
        if len(sys.argv) > 2:
            max_length = int(sys.argv[2])
        else:
            max_length_input = input("Enter maximum password length (default 5): ").strip()
            max_length = int(max_length_input) if max_length_input else 5
    except ValueError:
        print("Invalid max length. Using default value of 5.")
        max_length = 5
    
    # Warning for large search spaces
    if max_length > 6:
        charset = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        total_combinations = sum(len(charset) ** i for i in range(1, max_length + 1))
        print(f"\n⚠️  WARNING: This will try up to {total_combinations:,} combinations!")
        print("This could take a very long time. Consider starting with a smaller max_length.")
        
        confirm = input("Continue? (y/N): ").strip().lower()
        if confirm != 'y':
            print("Operation cancelled.")
            return
    
    # Start the cracking process
    result = brute_force_pdf_password(file_path, max_length)
    
    if result is not None:
        print(f"\nProcess completed. Password: '{result}'")
    else:
        print("\nProcess completed. Password not found.")


if __name__ == "__main__":
    main()
