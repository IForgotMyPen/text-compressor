from node import Node
from minheap import MinHeap

'''
The Huffman Tree to be used for Huffman encoding/decoding.
'''
class HuffmanTree:
    root = None

    def __init__(self):
        freqs = {}
        minheap = MinHeap()

        # open text file and read
        with open("test.txt") as file:
            text = file.read()

        # count characters in text file and add to frequency array
        for i in range(len(text)):
            char = text[i]
            freqs.update({char : freqs.get(char, 0) + 1})

        # loop through all key, value pairs, and add a new node to the MinHeap for each
        for k, v in freqs.items():
            minheap.heappush(Node(k, v))

        # continuously compress the MinHeap size as we build the tree
        while minheap.size > 0:
            # if there is only one node left, it should be the root of the tree
            if minheap.size == 1:
                self.root = minheap.heappop()
            # pop the two lowest Nodes, and create a parent Node for them, then add that to the tree
            else:
                pop1 = minheap.heappop()
                pop2 = minheap.heappop()

                minheap.heappush(Node(None, pop1.freq + pop2.freq, pop1, pop2))

        print_tree(self.root)

'''
JUST FOR TESTING PURPOSES - WRITTEN BY GEMINI
'''
def print_tree(node, prefix="", is_left=True, is_root=True):
    """
    Prints a binary tree sideways in the console.
    Right children appear at the top; left children appear at the bottom.
    """
    if node is None:
        return

    # 1. Print the right subtree first (appears at the top)
    if node.right:
        new_prefix = prefix + ("    " if is_root else ("│   " if is_left else "    "))
        print_tree(node.right, new_prefix, is_left=False, is_root=False)

    # 2. Print the current node
    # Using repr() ensures whitespace characters like '\n' or ' ' are clearly visible
    char_display = repr(node.char) if node.char is not None else "None"
    label = f"({char_display}: {node.freq})"

    if is_root:
        print(label)
    else:
        connector = "└── " if is_left else "┌── "
        print(prefix + connector + label)

    # 3. Print the left subtree last (appears at the bottom)
    if node.left:
        new_prefix = prefix + ("    " if is_root else ("    " if is_left else "│   "))
        print_tree(node.left, new_prefix, is_left=True, is_root=False)

ht = HuffmanTree()