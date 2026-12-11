'''
Node class for Huffman Tree encoding/decoding. 

char: the character associated with this Node. If Node is a parent, then set to None.
freq: the frequency of the character in the text file.
'''
class Node:
    def __init__(self, char, freq, left = None, right = None):
        self.char = char
        self.freq = freq

        self.left = left
        self.right = right
