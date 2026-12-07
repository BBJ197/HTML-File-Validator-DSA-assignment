class Stack:
    def __init__(self):
        self.array = []
    
    def len(self):
        return len(self.array)
        
    def push(self, data):
            self.array.append(data)
        
    def is_empty(self):
        if len(self.array) > 0:
            return False
        else:
            return True
    
    def pop(self):
        if self.is_empty() is False:
            return self.array.pop()
        else:
            return "the array is empty"
    
    def peek(self):
        if self.is_empty() is False:
            return self.array[-1]
        else:
            return "the array is empty"