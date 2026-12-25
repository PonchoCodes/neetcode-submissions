class DynamicArray:
    
    def __init__(self, capacity: int):
        ## Maximum size
        self.capacity = capacity
        ## Current size (number of elements in array)
        self.size = 0
        ## The "Array" which is only an array in name since it isnt actually faster than a python list, since its just a limited python list. Which I think defeats the point of the problem but whatever, later I might revisit and see if I can actually make an array in python. Maybe with tuples
        self.block = [0] * capacity

    def add(self, toAdd) -> None:
            if self.block < self.getCapacity():
                self.block.append(toAdd)

    def get(self, i: int) -> int:
        return self.block[i]

    def set(self, i: int, n: int) -> None:
        self.block[i] = n

    def pushback(self, n: int) -> None:
        self.block.remove(self.block[n])
        self.block.add[n]

    def popback(self) -> int:
        lastElementIndex = len(self.block)
        lastElement = self.block[lastElementIndex]
        self.block.remove(lastElement)
        return lastElement

    def resize(self) -> None:
        self.capacity = self.capacity * 2
        self.block = self.block.append([0]* self.capacity/2)

    def getSize(self) -> int:
        count = 0
        for element in self.block:
            count += count
        return count
    
    def getCapacity(self) -> int:
        return self.capacity
    