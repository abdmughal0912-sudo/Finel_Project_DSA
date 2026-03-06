class MyArray:
    def __init__(self , total_size , used_size):
        self.total_size = total_size
        self.used_size = used_size
        self.ptr = [0] * total_size

    def set_value(self):
        for i in range(self.used_size):
            self.ptr[i] = int(input("Enter value: "))
    
    def show(self):
        for i in range(self.used_size):
            print(self.ptr[i] , end="->")

    def array_Insertion(self , element , index):
        if self.used_size >= self.total_size:
            return -1
        
        for i in range(self.used_size - 1 , index - 1 , -1):
            self.ptr[i + 1] = self.ptr[i]

        self.ptr[index] = element
        self.used_size += 1
        return 1
    
    def array_deletion(self , index):
        for i in range(index , self.used_size - 1):
            self.ptr[i] = self.ptr[i + 1]

        self.used_size -= 1

    def display(self):
        for i in range(self.used_size):
            print(self.ptr[i] , end="->")

    def linear_search(self , searching_element):
        for i in range(self.used_size):
            if (self.ptr[i] == searching_element):
                return i
        
        return -1
        
    def binary_search(self , searching_element):
        low = 0
        high = self.used_size - 1

        while low <= high:
            mid = (low + high) // 2
            if self.ptr[mid] == searching_element:
                return mid
            elif self.ptr[mid] <= searching_element:
                low = mid + 1
            else:
                high = mid - 1
            
        return -1


# Main Programme 
marks = MyArray(100 , 10)
print("We are Setting Value in this Array\n")
marks.set_value()
print("We are displaying the show function\n")
marks.show()
print("\nWe are Insertion Element in the Array")
marks.array_Insertion(93 , 3)
print("\nWe are showing Elements after the Insertion\n")
marks.display()
print("\nWe are Deleting Element in the Array\n")
marks.array_deletion(3)
print("We are showing Elements after the Deletion")
marks.display()
print("\nWe are using the Searching Technique of Linear Search")
index = marks.linear_search(1)
if(index != -1):
    print(f"The Element is at {index} Index")
else:
    print("Element not Found")
print("\nWe are using the Searching Technique of Binary Search")
Binary = marks.binary_search(2)
print(f"The searching Element is at {Binary} Index")