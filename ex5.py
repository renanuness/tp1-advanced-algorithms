from ex4 import eh_heap
import math

def priority(i):
    if i == None:
        return -1
    return i

class Heap:
    def __init__(self, A=None):
        if A == None:
            self.A = []
        else:
            if eh_heap(A, priority):
                self.A = [x for x in A]
            else:
                self.A = []
                [self.add(x) for x in A]

    def add(self, value):
        self.A.append(value)

        new_item_index = len(self.A) - 1

        while self.is_bigger_than_parent(new_item_index):
            new_item_index = self.change_with_parent(new_item_index)
            
    def is_bigger_than_parent(self, index):
        parent_index = self.get_parent_index(index)

        if parent_index < 0:
            return False

        return self.A[parent_index] < self.A[index]

    def change_with_parent(self, index):
        parent_index = self.get_parent_index(index)
        self.A[parent_index], self.A[index] = self.A[index], self.A[parent_index]
        return parent_index
        
    def get_parent_index(self, index):
        if index == 0:
            return -1
        parent_index = (index-2)/2 if index % 2 == 0 else (index-1)/2
        return int(parent_index)

    def count_levels(self):
        index = len(self.A)-1
        levels = 1
        while (index := self.get_parent_index(index)) >= 0:
            levels += 1
            
        return levels
    
    def print(self):
        for i, node in enumerate(self.A):
            div = 2 **(math.ceil(i/2)+1)
            log = math.log(div, 2)
            min = (2**log)-1
            current= min - i
            multiplier = 1 + (2*current)
            center = 100/div
            space = 0
            if i % 2 == 0:
                space = int(math.floor(center * multiplier))
            else:
                space = int(math.floor(center * multiplier))
                print("\n", end="")

            print(" "*space, node, end="")
            
if __name__ == "__main__":
    a = [9,8,7,6,5,4,3]
    heap = Heap(a)

    heap.add(10)
    print(heap.A)    


    b = [3,9,1,6,2,7,5]
    heap2 = Heap(b)
    print(heap2.A)

    # Exercício 13
    levels = heap.count_levels()
    print("Heap 1: ",levels)

    levels = heap2.count_levels()
    print("Heap 2: ",levels)
