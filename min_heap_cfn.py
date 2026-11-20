from character_frequency_node import CharacterFrequencyNode as CFN # abbreviated "CFN" or "cfn" in this file

'''
This class is a min-heap implementation specifically for character frequency nodes (CFNs).
'''
class MinHeapCFN:
    '''
    This constructor initializes the array of CFNs for the MinHeapCFN.
    '''
    def __init__(self):
        self.arr = []
        self.size = 0

    '''
    This function pushes a CFN to the MinHeapCFN. Inserts to end of array and then percolates up.
    '''
    def heappush(self, cfn):
        self.arr.append(cfn)

        # percolate up, swaps parent and child if parent > child, then updates index
        i = len(self.arr) - 1
        while (i > 0) and (self.arr[(i - 1) // 2].freq > self.arr[i].freq):
            self.arr[i], self.arr[(i - 1) // 2] = self.arr[(i - 1) // 2], self.arr[i]

            i = (i - 1) // 2

        self.size += 1

    '''
    This function pops the minimum CFN from the MinHeapCFN. Swaps last element with root and then percolates down.
    '''
    def heappop(self):
        # store root to return, move last element to root, then remove last element
        cfn_to_return = self.arr[0]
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
        return cfn_to_return

# MH = MinHeapCFN()
# MH.heappush(CFN('a', 34))
# MH.heappush(CFN('a', 123))
# MH.heappush(CFN('a', 3))
# MH.heappush(CFN('a', 35))
# MH.heappush(CFN('b', 500))
# MH.heappush(CFN('f', 12))
# MH.heappush(CFN('z', 2))

# for i in range(len(MH.arr)):
#     popped = MH.heappop()
#     print(f"{popped.char}, {popped.freq}")