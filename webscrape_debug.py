#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Mar  3 16:26:55 2026

@author: joshtrued
"""

import requests
import os

def download_shakespeare():
    plays = {
        'hamlet': 'https://www.gutenberg.org/files/1524/1524-0.txt',
        
    }
    
    # Check current directory
    current_dir = os.getcwd()
    print(f"Current working directory: {current_dir}")
    
    # Try to create directory
    try:
        os.makedirs('data/raw')
        print("Directory data-raw is ready")
    except Exception as e:
        print(f"Directory error: {e}")
        return
    
    for play_name, url in plays.items():
        print(f"\nAttempting to download {play_name} from:")
        print(url)
        
        try:
            # Add timeout and headers
            headers = {'User-Agent': 'Mozilla/5.0'}
            response = requests.get(url, headers=headers, timeout=10)
            
            print(f"Status code: {response.status_code}")
            print(f"Response size: {len(response.text)} characters")
            
            if response.status_code == 200 and len(response.text) > 1000:
                filepath = f'data/raw/{play_name}.txt'
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(response.text)
                print(f"✓ SUCCESS: Downloaded {play_name} to {os.path.abspath(filepath)}")
            else:
                print(f"✗ Failed: Status {response.status_code} or content too short")
                
        except requests.exceptions.ConnectionError:
            print("✗ Connection error - are you offline?")
        except requests.exceptions.Timeout:
            print("✗ Timeout - server too slow")
        except Exception as e:
            print(f"✗ Error: {type(e).__name__}: {e}")

if __name__ == "__main__":
    download_shakespeare()