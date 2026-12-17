# Binary Tree – Python Data Structure

A beginner-friendly binary tree in Python: build it, print it as a diagram and walk it three ways.

## Overview

A small, readable Python program for learning how binary trees work. It builds a six-node tree, draws its structure in the terminal and prints the three classic depth-first traversals, each implemented with recursion.

## Features

- `TreeNode` class with a value and left/right children
- Console diagram of the tree (`L---` / `R---` branches, indented by depth)
- Recursive in-order, pre-order and post-order traversals
- Expected output written next to every traversal for quick checking

## How it works

Each traversal visits the same nodes in a different order. **In-order** (left, root, right) prints a binary search tree in sorted order; **pre-order** (root, left, right) is the order you would copy a tree in; **post-order** (left, right, root) is the order you would delete it in.

## Built with

- Python 3 (standard library only)

## Run it locally

```bash
python3 BinaryTree.py
```

Output:

```text
--- Visual Tree Structure ---
Root: 10
    L--- 5
        L--- 2
        R--- 7
    R--- 15
        R--- 20

In-order (Left, Root, Right):
2 5 7 10 15 20

Pre-order (Root, Left, Right):
10 5 2 7 15 20

Post-order (Left, Right, Root):
2 7 5 20 15 10
```

## Project structure

```text
Binary-Tree-Python/
├── BinaryTree.py
└── README.md
```

## Author

**Somnath Low**

- Portfolio: https://somnathlow.vercel.app
- GitHub: [@itzSomnath](https://github.com/itzSomnath)
