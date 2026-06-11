"""
Python Data Structures - Single File Learning Project
=====================================================
This file contains the most important Python data structures
with examples and mini implementations.

Run:
    python data_structures.py
"""

# =========================================================
# 1. LIST
# =========================================================

print("\n===== LIST =====")

numbers = [10, 20, 30, 40]
print("Original List:", numbers)

# Add item
numbers.append(50)
print("After append:", numbers)

# Insert item
numbers.insert(1, 15)
print("After insert:", numbers)

# Remove item
numbers.remove(30)
print("After remove:", numbers)

# Access item
print("First item:", numbers[0])

# Loop
for n in numbers:
    print("List item:", n)


# =========================================================
# 2. TUPLE
# =========================================================

print("\n===== TUPLE =====")

person = ("Touhid", 25, "Developer")
print(person)

print("Name:", person[0])

# Tuple cannot be changed
# person[0] = "New"  # ERROR


# =========================================================
# 3. SET
# =========================================================

print("\n===== SET =====")

unique_numbers = {1, 2, 3, 3, 4, 5}
print("Set:", unique_numbers)

unique_numbers.add(10)
print("After add:", unique_numbers)

unique_numbers.remove(2)
print("After remove:", unique_numbers)


# =========================================================
# 4. DICTIONARY
# =========================================================

print("\n===== DICTIONARY =====")

user = {
    "name": "Touhid",
    "email": "touhid@example.com",
    "age": 25
}

print(user)
print("Name:", user["name"])

# Add new key
user["country"] = "Bangladesh"
print(user)

# Loop dictionary
for key, value in user.items():
    print(key, "=>", value)


# =========================================================
# 5. STACK (LIFO)
# =========================================================

print("\n===== STACK =====")

stack = []

# Push
stack.append("A")
stack.append("B")
stack.append("C")

print("Stack:", stack)

# Pop
last_item = stack.pop()
print("Popped:", last_item)
print("Stack after pop:", stack)


# =========================================================
# 6. QUEUE (FIFO)
# =========================================================

print("\n===== QUEUE =====")

from collections import deque

queue = deque()

queue.append("First")
queue.append("Second")
queue.append("Third")

print("Queue:", queue)

first_out = queue.popleft()
print("Removed:", first_out)
print("Queue after remove:", queue)


# =========================================================
# 7. LINKED LIST
# =========================================================

print("\n===== LINKED LIST =====")

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node

    def display(self):
        current = self.head

        while current:
            print(current.data, end=" -> ")
            current = current.next

        print("None")


linked_list = LinkedList()
linked_list.append(10)
linked_list.append(20)
linked_list.append(30)
linked_list.display()


# =========================================================
# 8. HASH TABLE
# =========================================================

print("\n===== HASH TABLE =====")

# Python dictionary is a hash table internally
hash_table = {}

hash_table["id"] = 101
hash_table["name"] = "Python"

print(hash_table)
print("Name:", hash_table["name"])


# =========================================================
# 9. TREE
# =========================================================

print("\n===== TREE =====")

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# Create tree
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)


def inorder(node):
    if node:
        inorder(node.left)
        print(node.value)
        inorder(node.right)


print("Inorder Traversal:")
inorder(root)


# =========================================================
# 10. BINARY SEARCH TREE (BST)
# =========================================================

print("\n===== BINARY SEARCH TREE =====")

class BSTNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

    def insert(self, value):
        if value < self.value:
            if self.left is None:
                self.left = BSTNode(value)
            else:
                self.left.insert(value)
        else:
            if self.right is None:
                self.right = BSTNode(value)
            else:
                self.right.insert(value)

    def inorder(self):
        if self.left:
            self.left.inorder()

        print(self.value)

        if self.right:
            self.right.inorder()


bst = BSTNode(50)
bst.insert(30)
bst.insert(70)
bst.insert(20)
bst.insert(40)
bst.insert(60)
bst.insert(80)

print("BST Inorder:")
bst.inorder()


# =========================================================
# 11. GRAPH
# =========================================================

print("\n===== GRAPH =====")

graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["B", "C"]
}

print(graph)

for node, connections in graph.items():
    print(node, "=>", connections)


# =========================================================
# 12. HEAP
# =========================================================

print("\n===== HEAP =====")

import heapq

heap = []

heapq.heappush(heap, 30)
heapq.heappush(heap, 10)
heapq.heappush(heap, 20)
heapq.heappush(heap, 5)

print("Heap:", heap)

smallest = heapq.heappop(heap)
print("Smallest:", smallest)
print("Heap after pop:", heap)


# =========================================================
# 13. DEQUE
# =========================================================

print("\n===== DEQUE =====")

from collections import deque

my_deque = deque([1, 2, 3])

my_deque.append(4)
my_deque.appendleft(0)

print(my_deque)

my_deque.pop()
my_deque.popleft()

print(my_deque)


# =========================================================
# 14. ARRAY
# =========================================================

print("\n===== ARRAY =====")

from array import array

arr = array('i', [1, 2, 3, 4, 5])

print(arr)

arr.append(6)
print(arr)


# =========================================================
# 15. CUSTOM CLASS OBJECT DATA
# =========================================================

print("\n===== CLASS OBJECT =====")

class Product:
    def __init__(self, id, name, price):
        self.id = id
        self.name = name
        self.price = price

    def show(self):
        print(f"ID: {self.id}")
        print(f"Name: {self.name}")
        print(f"Price: {self.price}")


product1 = Product(1, "Laptop", 50000)
product1.show()


# =========================================================
# 16. SEARCHING ALGORITHMS
# =========================================================

print("\n===== LINEAR SEARCH =====")


def linear_search(data, target):
    for index, value in enumerate(data):
        if value == target:
            return index

    return -1


items = [10, 20, 30, 40, 50]
result = linear_search(items, 40)

print("Found at index:", result)


print("\n===== BINARY SEARCH =====")


def binary_search(data, target):
    left = 0
    right = len(data) - 1

    while left <= right:
        mid = (left + right) // 2

        if data[mid] == target:
            return mid

        elif data[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return -1


sorted_items = [10, 20, 30, 40, 50, 60]
result = binary_search(sorted_items, 50)

print("Found at index:", result)


# =========================================================
# 17. SORTING ALGORITHMS
# =========================================================

print("\n===== BUBBLE SORT =====")


def bubble_sort(data):
    n = len(data)

    for i in range(n):
        for j in range(0, n - i - 1):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]

    return data


unsorted_data = [64, 34, 25, 12, 22, 11, 90]
print("Before Sort:", unsorted_data)
print("After Sort:", bubble_sort(unsorted_data))


# =========================================================
# 18. COMPREHENSION
# =========================================================

print("\n===== LIST COMPREHENSION =====")

squares = [x * x for x in range(1, 6)]
print(squares)


# =========================================================
# 19. COLLECTIONS COUNTER
# =========================================================

print("\n===== COUNTER =====")

from collections import Counter

letters = ["a", "b", "a", "c", "b", "a"]
counter = Counter(letters)

print(counter)


# =========================================================
# 20. DEFAULTDICT
# =========================================================

print("\n===== DEFAULTDICT =====")

from collections import defaultdict

student_marks = defaultdict(list)

student_marks["Python"].append(90)
student_marks["PHP"].append(80)

print(student_marks)


# =========================================================
# REAL WEB DEVELOPMENT EXAMPLE
# =========================================================

print("\n===== WEB DEVELOPMENT DATA EXAMPLE =====")

users = [
    {
        "id": 1,
        "name": "Touhid",
        "email": "touhid@example.com"
    },
    {
        "id": 2,
        "name": "Rahim",
        "email": "rahim@example.com"
    }
]

# Simulate API response
response = {
    "success": True,
    "message": "Users Loaded",
    "data": users
}

print(response)


# =========================================================
# BIG O CHEAT SHEET
# =========================================================

print("\n===== BIG O CHEAT SHEET =====")

big_o = {
    "List Access": "O(1)",
    "List Search": "O(n)",
    "Dictionary Access": "O(1)",
    "Dictionary Search": "O(1)",
    "Binary Search": "O(log n)",
    "Bubble Sort": "O(n^2)",
}

for operation, complexity in big_o.items():
    print(operation, "=>", complexity)


# =========================================================
# END
# =========================================================

print("\n===== FINISHED LEARNING DATA STRUCTURES =====")
