from node import Node

'''
MinHeap class for Huffman Tree encoding/decoding.
'''
class MinHeap:
    arr = []
    size = 0

    '''
    This function pushes a Node to the MinHeap. Inserts to end of array and then percolates up.
    '''
    def heappush(self, node):
        self.arr.append(node)

        # percolate up, swaps parent and child if parent > child, then updates index
        i = len(self.arr) - 1
        while (i > 0) and (self.arr[(i - 1) // 2].freq > self.arr[i].freq):
            self.arr[i], self.arr[(i - 1) // 2] = self.arr[(i - 1) // 2], self.arr[i]

            i = (i - 1) // 2

        self.size += 1

    '''
    This function pops the minimum None from the MinHeap. Swaps last element with root and then percolates down.
    '''
    def heappop(self):
        # store root to return, move last element to root, then remove last element
        node_to_return = self.arr[0]
        self.arr[0] = self.arr[-1]
        self.arr.pop(-1)

        # percolate down, finds smallest child and swaps parent and child if parent > child, then updates index
        i = 0
        n = len(self.arr)
        while True:
            min_idx = i
            left_idx = 2 * i + 1
            right_idx = 2* i + 2

            if (left_idx < n) and (self.arr[left_idx].freq < self.arr[min_idx].freq):
                min_idx = left_idx
            if (right_idx < n) and (self.arr[right_idx].freq < self.arr[min_idx].freq):
                min_idx = right_idx

            if min_idx != i:
                self.arr[i], self.arr[min_idx] = self.arr[min_idx], self.arr[i]
                i = min_idx
            else:
                break

        self.size -= 1
        return node_to_return
    