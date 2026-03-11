#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Mar  3 16:43:32 2026

@author: joshtrued
"""
text = "The old man loved to walk his dog around midnight."

evens= text[::2]
odds = text[1::2]

print(evens)
print(odds)

result = []
for i in range(len(odds)):  # odds is shorter for odd-length strings
    result.append(evens[i])
    result.append(odds[i])
# Add the last even character if needed
if len(evens) > len(odds):
    result.append(evens[-1])

reconstructed = ''.join(result)
print(reconstructed) 

# a separate function to create a mirrored string. 
def mirror(s):
    reversetxt = s[::-1]
    s=s+reversetxt
    print(s)
    return s

s="Chickenlittle"
mirror(s)