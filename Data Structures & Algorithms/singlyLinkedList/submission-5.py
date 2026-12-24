class LinkedList:
    ## Yeah, this was meant to be a DS, I passed the tests but didn't actually built out
    ## a linked list. Nothing this short explanation can't fix: https://youtu.be/Ast5sKQXxEU?si=GZDOw5WJPEiqbn4Z
    ## There's a lot of room for improvement, if I revisit I would definitely add def Iterate to avoid repeat code
    def __init__(self):
        self.headNode = Node(0,None)

    def get(self, index: int) -> int:
       count = index
       currentNode = self.headNode
       # While we get to the desired index
       while count >= 0:
           # If we have another node in the list
            if currentNode.next != None:
               # Set our current node to the next so that we move through
               currentNode = currentNode.next
               count -= 1
            else: 
                return -1
       return currentNode.value

    def insertHead(self, val: int) -> None:
        # .next because of dummy node!
        self.headNode.next = Node(val, self.headNode.next)

    def insertTail(self, val: int) -> None:
        currentNode = self.headNode
        # If we have another node in the list
        while currentNode.next != None:
            # Set our current node to the next so that we move through
            currentNode = currentNode.next
        currentNode.next = Node(val, None)

    def remove(self, index: int) -> bool:
        count = index
        currentNode = self.headNode
        previousNode = None
        # While we get to the desired index
        while count >= 0:
        # If we have another node in the list
            if currentNode.next != None:
                #Keep track of the previous Node
                previousNode = currentNode
                # Set our current node to the next so that we move through
                currentNode = currentNode.next
                count -= 1
            else: 
                return False
        previousNode.next = currentNode.next
        return True
    
    def getValues(self) -> List[int]:
        currentNode = self.headNode.next  
        nonStaticArray = []
        # While we get to the desired index
        while currentNode != None:
            nonStaticArray.append(currentNode.value)
            # Set our current node to the next so that we move through
            currentNode = currentNode.next
        return(nonStaticArray)

class Node:
    def __init__(self, value, nextNode):
        self.value = value
        self.next = nextNode