# Baseball Game Problem. 
class Solution:
    def calPoints(self, operations: List[str]) -> int:
    # First create our stack
        scores = Stack()
        # Go through each input
        for element in operations:
            if element == '+':
                # Get latest 2 scores
                firstScore = scores.pop()
                secondScore = scores.peek()
                newScore = firstScore + secondScore
                # Remember to add back the first score
                scores.push(firstScore)
                # Record our new score
                scores.push(newScore)
            elif element == 'D':
                previousScore = scores.peek()
                scores.push(2 * previousScore)
            elif element == 'C':
                scores.pop()
            else:
                scores.push(int(element))
        # Now return the sum of scores
        return sum(scores.stack)
    
# Stack DS
class Stack:
    def __init__(self):
        self.stack = []
        self.size = 0
    def push(self, element):
        self.stack.append(element)
        self.size += 1
    def peek(self):
        return self.stack[self.size - 1]
    def pop(self):
        toReturn = self.stack[self.size - 1]
        del self.stack[-1]
        self.size -= 1
        return toReturn

# This was my first time working with stacks in a while
# In future solutions ill just work with a stack without typing its class

        