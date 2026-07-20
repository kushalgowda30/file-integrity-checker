# File Integrity Checker

A simple Python tool that monitors a folder for unauthorized changes 
by hashing files and comparing them against a saved baseline.

## What it does
- `--scan`: creates a baseline of SHA-256 hashes for all files in a folder
- `--check`: compares current files against the baseline and reports 
  modified, new, or deleted files

## Usage
python checker.py --scan
python checker.py --check

## Why I built this
Built to learn hashing and file integrity monitoring as part of my cybersecurity 
self-study.