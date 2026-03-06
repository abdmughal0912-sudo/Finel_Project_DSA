class Stack:
    def __init__(self , size):
        self.size = size
        self.top = -1
        self.arr = [0] * size

    def is_empty(self):
        return self.top == -1

    def is_full(self):
        return self.top == self.size - 1
    
    def push(self, val):
        if self.is_full():
            print("The Stack is Full. Cannot push into the stack.")
        else:
            self.top += 1
            self.arr[self.top] = val

    def pop(self):
        if self.is_empty():
            print("Stack is Empty. Cannot pop from the stack.")
            return None
        else:
            val = self.arr[self.top]
            self.top -= 1
            return val
        
    def peek(self, j):
        array_index = self.top - j + 1
        if array_index < 0:
            print("Not a valid position in Stack.")
            return -1
        else:
            return self.arr[array_index]

    def is_top(self):
        if not self.is_empty():
            return self.arr[self.top]
        return None

    def is_bottom(self):
        if not self.is_empty():
            return self.arr[0]
        return None

# Main Programe 
s = Stack(5)

if s.is_empty():
    print("The Stack is Empty")
else:
    print("The Stack is not Empty")

print("\n")

if s.is_full():
    print("The Stack is Full")
else:
    print("The Stack is not Full")

print("\n")

print("Before Pushing isFull", s.is_full())
print("Before Pushing isEmpty", s.is_empty())

s.push(12)
s.push(11)
s.push(7)
s.push(92)
s.push(62)

print("After Pushing isFull", s.is_full())
print("After Pushing isEmpty", s.is_empty())

print("The value which is popped from the stack is:", s.pop())

for j in range(1, s.top + 2):
    print(f"The value at position {j} is {s.peek(j)}")

print()
print("The value at the top of stack is", s.is_top())
print("The value at the Bottom of stack is", s.is_bottom())