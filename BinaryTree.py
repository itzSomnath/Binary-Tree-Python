class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def print_tree(node, level=0, prefix="Root: "):
    """
    Prints a visual representation of the tree structure in the console.
    """
    if node is not None:
        print(" " * (level * 4) + prefix + str(node.val))
        if node.left or node.right:
            print_tree(node.left, level + 1, "L--- ")
            print_tree(node.right, level + 1, "R--- ")

# 1. Constructing the Tree
#        10
#       /  \
#      5    15
#     / \     \
#    2   7     20

root = TreeNode(10)
root.left = TreeNode(5)
root.right = TreeNode(15)
root.left.left = TreeNode(2)
root.left.right = TreeNode(7)
root.right.right = TreeNode(20)

# 2. Visualizing the Structure
print("--- Visual Tree Structure ---")
print_tree(root)
print("\n" + "-"*30 + "\n")

# 3. Traversal Methods
def inorder(node):
    if node:
        inorder(node.left)
        print(node.val, end=" ")
        inorder(node.right)

def preorder(node):
    if node:
        print(node.val, end=" ")
        preorder(node.left)
        preorder(node.right)

def postorder(node):
    if node:
        postorder(node.left)
        postorder(node.right)
        print(node.val, end=" ")

print("In-order (Left, Root, Right):")
inorder(root) # Expected: 2 5 7 10 15 20

print("\n\nPre-order (Root, Left, Right):")
preorder(root) # Expected: 10 5 2 7 15 20

print("\n\nPost-order (Left, Right, Root):")
postorder(root) # Expected: 2 7 5 20 15 10