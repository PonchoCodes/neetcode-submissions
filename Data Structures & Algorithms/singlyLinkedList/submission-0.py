class LinkedList:
    
    def __init__(self):
        self.block = [0]

    
    def get(self, index: int) -> int:
        if len(self.block) < (index + 1):
            return -1
        else:
            return self.block[index]


    def insertHead(self, val: int) -> None:
        currentList = self.block
        newBlock = [val] + currentList
        self.block = newBlock

    def insertTail(self, val: int) -> None:
        self.block.append(val)

    def remove(self, index: int) -> bool:
        if len(self.block) < (index + 1):
            return False
        else:
            self.block[index].pop
            return True

    def getValues(self) -> List[int]:
        return self.block
