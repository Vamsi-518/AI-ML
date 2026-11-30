"""
#Encapsulation
class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance
    def get_balance(self):
        return self.__balance
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
account = BankAccount("Krishna", 5000)
print(account.name)
print(account.get_balance())
account.deposit(2000)
print(account.get_balance())
"""
"""
# Abstraction

from abc import ABC, abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass
class Car(Vehicle):
    def start(self):
        print("Car starts with a key")
class Bike(Vehicle):
    def start(self):
        print("Bike starts with a button")
car = Car()
bike = Bike()
car.start()
bike.start()
"""
"""
# Polymorphism

class Dog:
    def sound(self):
        print("Dog says Woof")
class Cat:
    def sound(self):
        print("Cat says Meow")
dog = Dog()
cat = Cat()
dog.sound()
cat.sound()
"""
"""
# Multiple Inheritance
class Father:
    def skills(self):
        print("Driving")
class Mother:
    def cooking(self):
        print("Cooking")
class Child(Father, Mother):
    pass
child = Child()
child.skills()
child.cooking()
"""
"""
# Method Overriding

class Animal:
    def sound(self):
        print("Animal makes a sound")
class Dog(Animal):
    def sound(self):
        print("Dog says Woof")
animal = Animal()
dog = Dog()
animal.sound()
dog.sound()
"""
"""
#super()

class Person:
    def __init__(self, name):
        self.name = name
class Student(Person):
    def __init__(self, name, course):
        super().__init__(name)
        self.course = course
student = Student("Krishna", "Python")
print(student.name)
print(student.course)
"""
"""
# MRO — Method Resolution Order
class A:
    def show(self):
        print("A")
class B(A):
    def show(self):
        print("B")
class C(A):
    def show(self):
        print("C")
class D(B, C):
    pass
obj = D()
obj.show()
print(D.mro())
"""
"""
# Magic / Dunder Methods
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}"
student = Student("Krishna", 22)
print(student)
"""
"""
# Dunder __add__
class Number:
    def __init__(self, value):
        self.value = value
    def __add__(self, other):
        return self.value + other.value
num1 = Number(10)
num2 = Number(20)
print(num1 + num2)
"""

#Infosys Advanced Python Coding – Next 10 Programs

#1. Longest Substring Without Repeating Characters
s = input("Enter a string: ")

seen = {}
left = 0
max_length = 0
result = ""

for right in range(len(s)):
    char = s[right]

    if char in seen and seen[char] >= left:
        left = seen[char] + 1

    seen[char] = right

    if right - left + 1 > max_length:
        max_length = right - left + 1
        result = s[left:right + 1]

print("Longest Substring:", result)
print("Length:", max_length)


#2. Find All Pairs With Given Sum
arr = list(map(int, input().split()))
target = int(input("Enter target: "))

seen = set()
pairs = set()

for num in arr:
    complement = target - num

    if complement in seen:
        pairs.add(tuple(sorted((num, complement))))

    seen.add(num)

if pairs:
    for pair in sorted(pairs):
        print(pair)
else:
    print("No pairs found")

#3. Rotate an Array by K Positions
arr = list(map(int, input("Enter array: ").split()))
k = int(input("Enter rotation: "))

if arr:
    k = k % len(arr)
    rotated = arr[-k:] + arr[:-k] if k else arr
    print("Rotated Array:", rotated)
else:
    print("Empty array")

#4. Merge Two Sorted Arrays Without sort()
a = list(map(int, input("Enter first array: ").split()))
b = list(map(int, input("Enter second array: ").split()))

i = 0
j = 0
merged = []

while i < len(a) and j < len(b):

    if a[i] <= b[j]:
        merged.append(a[i])
        i += 1
    else:
        merged.append(b[j])
        j += 1

merged.extend(a[i:])
merged.extend(b[j:])

print("Merged Array:", merged)

#
s = input("Enter a string: ")

result = ""

def expand(left, right):
    while left >= 0 and right < len(s) and s[left] == s[right]:
        left -= 1
        right += 1

    return s[left + 1:right]

for i in range(len(s)):
    odd = expand(i, i)
    even = expand(i, i + 1)

    if len(odd) > len(result):
        result = odd

    if len(even) > len(result):
        result = even

print("Longest Palindrome:", result)


#6. Spiral Traversal of a Matrix
rows = int(input("Enter rows: "))
cols = int(input("Enter columns: "))

matrix = []

for i in range(rows):
    row = list(map(int, input().split()))
    matrix.append(row)

top = 0
bottom = rows - 1
left = 0
right = cols - 1

result = []

while top <= bottom and left <= right:

    for i in range(left, right + 1):
        result.append(matrix[top][i])
    top += 1

    for i in range(top, bottom + 1):
        result.append(matrix[i][right])
    right -= 1

    if top <= bottom:
        for i in range(right, left - 1, -1):
            result.append(matrix[bottom][i])
        bottom -= 1

    if left <= right:
        for i in range(bottom, top - 1, -1):
            result.append(matrix[i][left])
        left += 1

print("Spiral Order:", result)


#7. Find Majority Element
arr = list(map(int, input("Enter array: ").split()))

candidate = None
count = 0

for num in arr:
    if count == 0:
        candidate = num

    if num == candidate:
        count += 1
    else:
        count -= 1

if arr.count(candidate) > len(arr) // 2:
    print("Majority Element:", candidate)
else:
    print("No Majority Element")

#8. Longest Common Subsequence (LCS)
s2 = input("Enter second string: ")

m = len(s1)
n = len(s2)

dp = [[0] * (n + 1) for _ in range(m + 1)]

for i in range(1, m + 1):
    for j in range(1, n + 1):

        if s1[i - 1] == s2[j - 1]:
            dp[i][j] = 1 + dp[i - 1][j - 1]
        else:
            dp[i][j] = max(
                dp[i - 1][j],
                dp[i][j - 1]
            )

print("LCS Length:", dp[m][n])

i, j = m, n
result = []

while i > 0 and j > 0:
    if s1[i - 1] == s2[j - 1]:
        result.append(s1[i - 1])
        i -= 1
        j -= 1
    elif dp[i - 1][j] >= dp[i][j - 1]:
        i -= 1
    else:
        j -= 1

print("LCS:", "".join(reversed(result)))

#9. Minimum Number of Coins
coins = list(map(int, input("Enter coins: ").split()))
amount = int(input("Enter amount: "))

if any(c <= 0 for c in coins) or amount < 0:
    print("Invalid input")
else:
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], dp[i - coin] + 1)

    if dp[amount] == float('inf'):
        print("Amount cannot be formed")
    else:
        print("Minimum Coins:", dp[amount])

#10. Maximum Product Subarray
arr = list(map(int, input("Enter array: ").split()))

if not arr:
    print("Array is empty")
else:
    max_product = arr[0]
    min_product = arr[0]
    result = arr[0]

    for num in arr[1:]:

        if num < 0:
            max_product, min_product = min_product, max_product

        max_product = max(num, max_product * num)
        min_product = min(num, min_product * num)

        result = max(result, max_product)

    print("Maximum Product:", result)

#Infosys Python Coding Assignments – Next 10 Programs (Set 3)

#1. Find the Leaders in an Array
arr = list(map(int, input("Enter array: ").split()))

leaders = []
max_right = float('-inf')
for num in reversed(arr):
    if num > max_right:
        leaders.append(num)
        max_right = num
print("Leaders:", leaders[::-1])

#2. Find the Equilibrium Index
arr = list(map(int, input("Enter array: ").split()))
total = sum(arr)
left_sum = 0
found = False
for i in range(len(arr)):
    right_sum = total - left_sum - arr[i]
    if left_sum == right_sum:
        print("Equilibrium Index:", i)
        found = True
    left_sum += arr[i]
if not found:
    print("No Equilibrium Index")

#3. Find the Longest Consecutive Sequence
arr = list(map(int, input("Enter array: ").split()))

nums = set(arr)
longest = 0

for num in nums:
    if num - 1 not in nums:
        current = num
        count = 1

        while current + 1 in nums:
            current += 1
            count += 1

        longest = max(longest, count)

print("Longest Consecutive Sequence:", longest)

#4. Find the Product of Array Except Self
arr = list(map(int, input("Enter array: ").split()))

n = len(arr)
result = [1] * n
prefix = 1
for i in range(n):
    result[i] = prefix
    prefix *= arr[i]
suffix = 1
for i in range(n - 1, -1, -1):
    result[i] *= suffix
    suffix *= arr[i]
print("Product Array:", result)

#5. Find the Minimum Difference Between Two Elements
arr = list(map(int, input("Enter array: ").split()))

if len(arr) < 2:
    print("Need at least two elements")
else:
    arr.sort()
    min_diff = float('inf')
    pair = None
    for i in range(1, len(arr)):
        diff = arr[i] - arr[i - 1]
        if diff < min_diff:
            min_diff = diff
            pair = (arr[i - 1], arr[i])
    print("Minimum Difference:", min_diff)
    print("Pair:", pair)

#6. Check Whether Two Strings Are Rotations
s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

if len(s1) == len(s2) and s2 in (s1 + s1):
    print("Strings are rotations")
else:
    print("Strings are not rotations")

#7. Find the First Non-Repeating Character
s = input("Enter a string: ")

frequency = {}

for char in s:
    frequency[char] = frequency.get(char, 0) + 1

found = False

for char in s:
    if frequency[char] == 1:
        print("First Non-Repeating Character:", char)
        found = True
        break

if not found:
    print("No Non-Repeating Character")

#8. Find the Trapping Rain Water
arr = list(map(int, input("Enter heights: ").split()))
left = 0
right = len(arr) - 1
left_max = 0
right_max = 0
water = 0
while left < right:
    if arr[left] <= arr[right]:
        if arr[left] >= left_max:
            left_max = arr[left]
        else:
            water += left_max - arr[left]
        left += 1
    else:
        if arr[right] >= right_max:
            right_max = arr[right]
        else:
            water += right_max - arr[right]
        right -= 1
print("Trapped Rain Water:", water)

#9. Find the Number of Islands in a Matrix
rows = int(input("Enter rows: "))
cols = int(input("Enter columns: "))

grid = []

for i in range(rows):
    grid.append(list(map(int, input().split())))

def dfs(r, c):
    if (r < 0 or r >= rows or
        c < 0 or c >= cols or
        grid[r][c] == 0):
        return
    grid[r][c] = 0
    dfs(r + 1, c)
    dfs(r - 1, c)
    dfs(r, c + 1)
    dfs(r, c - 1)
islands = 0
for i in range(rows):
    for j in range(cols):
        if grid[i][j] == 1:
            islands += 1
            dfs(i, j)
print("Number of Islands:", islands)

#10. Coin Change – Count Number of Ways
coins = list(map(int, input("Enter coins: ").split()))
amount = int(input("Enter amount: "))
if amount < 0 or any(c <= 0 for c in coins):
    print("Invalid input")
else:
    dp = [0] * (amount + 1)
    dp[0] = 1
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] += dp[i - coin]
    print("Number of Ways:", dp[amount])

#Infosys Python Coding Assignments – Set 4 (10 Advanced Programs)


#1. Generate All Permutations of a String
def permute(s, answer=""):
    if len(s) == 0:
        print(answer)
        return

    for i in range(len(s)):
        ch = s[i]
        remaining = s[:i] + s[i+1:]
        permute(remaining, answer + ch)

s = input("Enter a string: ")
permute(s)

#2. Generate All Subsets of an Array
def subsets(arr, index=0, current=None):
    if current is None:
        current = []
    if index == len(arr):
        print(current)
        return
    subsets(arr, index + 1, current)
    subsets(arr, index + 1, current + [arr[index]])
arr = list(map(int, input("Enter array: ").split()))
subsets(arr)

#3. N-Queens Problem
def solve_n_queens(n):
    board = [-1] * n
    solutions = []

    def backtrack(row):
        if row == n:
            solutions.append(board.copy())
            return

        for col in range(n):
            safe = True

            for prev_row in range(row):
                prev_col = board[prev_row]

                if (prev_col == col or
                    abs(prev_col - col) == abs(prev_row - row)):
                    safe = False
                    break

            if safe:
                board[row] = col
                backtrack(row + 1)
                board[row] = -1

    backtrack(0)
    return solutions


n = int(input("Enter N: "))
solutions = solve_n_queens(n)

print("Total Solutions:", len(solutions))

for solution in solutions:
    for col in solution:
        print(" ".join(
            "Q" if j == col else "." for j in range(n)
        ))
    print()

#4. Binary Search – First and Last Occurrence
def first_occurrence(arr, target):
    left, right = 0, len(arr) - 1
    result = -1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            result = mid
            right = mid - 1
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return result


def last_occurrence(arr, target):
    left, right = 0, len(arr) - 1
    result = -1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            result = mid
            left = mid + 1
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return result
arr = list(map(int, input("Enter sorted array: ").split()))
target = int(input("Enter target: "))
print("First:", first_occurrence(arr, target))
print("Last:", last_occurrence(arr, target))

#5. Search in a Rotated Sorted Array
arr = list(map(int, input("Enter array: ").split()))
target = int(input("Enter target: "))

left = 0
right = len(arr) - 1
result = -1

while left <= right:
    mid = (left + right) // 2

    if arr[mid] == target:
        result = mid
        break

    if arr[left] <= arr[mid]:
        if arr[left] <= target < arr[mid]:
            right = mid - 1
        else:
            left = mid + 1
    else:
        if arr[mid] < target <= arr[right]:
            left = mid + 1
        else:
            right = mid - 1
print("Index:", result)

#6. Shortest Path in an Unweighted Graph (BFS)
from collections import deque
n = int(input("Enter number of vertices: "))
edges = int(input("Enter number of edges: "))
graph = [[] for _ in range(n)]
for _ in range(edges):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)
start = int(input("Enter source: "))
end = int(input("Enter destination: "))
queue = deque([start])
visited = {start}
parent = {start: None}
while queue:
    node = queue.popleft()
    if node == end:
        break
    for neighbor in graph[node]:
        if neighbor not in visited:
            visited.add(neighbor)
            parent[neighbor] = node
            queue.append(neighbor)
if end not in visited:
    print("No path found")
else:
    path = []
    current = end
    while current is not None:
        path.append(current)
        current = parent[current]
    path.reverse()
    print("Shortest Path:", path)
    print("Distance:", len(path) - 1)

#7. Detect Cycle in an Undirected Graph
n = int(input("Enter vertices: "))
e = int(input("Enter edges: "))

graph = [[] for _ in range(n)]

for _ in range(e):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)


def has_cycle(node, parent, visited):
    visited.add(node)

    for neighbor in graph[node]:
        if neighbor not in visited:
            if has_cycle(neighbor, node, visited):
                return True
        elif neighbor != parent:
            return True

    return False


visited = set()
cycle = False

for i in range(n):
    if i not in visited:
        if has_cycle(i, -1, visited):
            cycle = True
            break
print("Cycle Detected" if cycle else "No Cycle")

#8. 0/1 Knapsack Problem
n = int(input("Enter number of items: "))

weights = list(map(int, input("Enter weights: ").split()))
values = list(map(int, input("Enter values: ").split()))

capacity = int(input("Enter capacity: "))

if (len(weights) != n or len(values) != n or
        capacity < 0 or any(w < 0 for w in weights)):
    print("Invalid input")
else:
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(capacity + 1):

            if weights[i - 1] <= w:
                dp[i][w] = max(
                    values[i - 1] + dp[i - 1][w - weights[i - 1]],
                    dp[i - 1][w]
                )
            else:
                dp[i][w] = dp[i - 1][w]
    print("Maximum Value:", dp[n][capacity])

#9. Edit Distance Between Two Strings
s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

m = len(s1)
n = len(s2)

dp = [[0] * (n + 1) for _ in range(m + 1)]

for i in range(m + 1):
    dp[i][0] = i

for j in range(n + 1):
    dp[0][j] = j

for i in range(1, m + 1):
    for j in range(1, n + 1):

        if s1[i - 1] == s2[j - 1]:
            dp[i][j] = dp[i - 1][j - 1]
        else:
            dp[i][j] = 1 + min(
                dp[i - 1][j],
                dp[i][j - 1],
                dp[i - 1][j - 1]
            )
print("Minimum Edit Distance:", dp[m][n])

#10. Sudoku Solver Using Backtracking
def is_safe(board, row, col, num):
    for i in range(9):
        if board[row][i] == num:
            return False
        if board[i][col] == num:
            return False
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3
    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            if board[i][j] == num:
                return False
    return True
def solve(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                for num in range(1, 10):
                    if is_safe(board, row, col, num):
                        board[row][col] = num
                        if solve(board):
                            return True
                        board[row][col] = 0
                return False
    return True
board = []
print("Enter Sudoku (use 0 for empty cells):")
for _ in range(9):
    board.append(list(map(int, input().split())))
if solve(board):
    print("Solved Sudoku:")

    for row in board:
        print(*row)
else:
    print("No solution exists")

#Infosys Python Coding Assignments – Set 5 (10 Advanced Programs)

#1. Next Greater Element
arr = list(map(int, input("Enter array: ").split()))

stack = []
result = [-1] * len(arr)

for i in range(len(arr)):
    while stack and arr[i] > arr[stack[-1]]:
        index = stack.pop()
        result[index] = arr[i]

    stack.append(i)

print("Next Greater Elements:", result)

#2. Valid Parentheses Using Stackdef is_valid(s):
def is_valid(s):
    stack = []

    pairs = {
        ')': '(',
        '}': '{',
        ']': '['
    }

    for char in s:
        if char in "({[":
            stack.append(char)

        elif char in ")}]":
            if not stack or stack[-1] != pairs[char]:
                return False

            stack.pop()

    return len(stack) == 0


s = input("Enter expression: ")

if is_valid(s):
    print("Valid Parentheses")
else:
    print("Invalid Parentheses")

#3. Implement Queue Using Two Stacks
class Queue:
    def __init__(self):
        self.s1 = []
        self.s2 = []
    def enqueue(self, value):
        self.s1.append(value)
    def dequeue(self):
        if not self.s2:
            while self.s1:
                self.s2.append(self.s1.pop())
        if not self.s2:
            return "Queue is empty"
        return self.s2.pop()
    def display(self):
        print(self.s2[::-1] + self.s1)
q = Queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.display()
print("Removed:", q.dequeue())
q.display()\


#4. Reverse a Linked List
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def reverse(head):
    prev = None
    current = head

    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node

    return prev


def display(head):
    while head:
        print(head.data, end=" -> ")
        head = head.next
    print("None")
values = list(map(int, input("Enter values: ").split()))
head = None
tail = None
for value in values:
    new_node = Node(value)
    if head is None:
        head = new_node
        tail = new_node
    else:
        tail.next = new_node
        tail = new_node
print("Original List:")
display(head)
head = reverse(head)
print("Reversed List:")
display(head)

#5. Detect a Cycle in a Linked List
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
def has_cycle(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False
head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
head.next.next.next = Node(40)
# Create a cycle
head.next.next.next.next = head.next

if has_cycle(head):
    print("Cycle Detected")
else:
    print("No Cycle")

#6. Binary Tree Level Order Traversal
from collections import deque
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
def level_order(root):
    if root is None:
        return
    queue = deque([root])
    while queue:
        node = queue.popleft()
        print(node.data, end=" ")
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)
print("Level Order Traversal:")
level_order(root)

#7. Find the Height of a Binary Tree
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
def height(root):
    if root is None:
        return 0
    left_height = height(root.left)
    right_height = height(root.right)
    return 1 + max(left_height, right_height)
root = Node(10)
root.left = Node(20)
root.right = Node(30)
root.left.left = Node(40)
root.left.right = Node(50)
print("Tree Height:", height(root))

#8. Activity Selection Problem (Greedy Algorithm)
n = int(input("Enter number of activities: "))
activities = []
for i in range(n):
    start, end = map(int, input().split())
    activities.append((start, end))
activities.sort(key=lambda x: x[1])
selected = []
last_end = float('-inf')
for start, end in activities:
    if start >= last_end:
        selected.append((start, end))
        last_end = end
print("Selected Activities:", selected)
print("Maximum Activities:", len(selected))

#9. Maximum Sum of Non-Adjacent Elements
arr = list(map(int, input("Enter array: ").split()))
if not arr:
    print("Maximum Sum: 0")
else:
    prev2 = 0
    prev1 = 0
    for num in arr:
        current = max(prev1, prev2 + num)
        prev2 = prev1
        prev1 = current
    print("Maximum Sum:", prev1)
#10. Find the Median of Two Sorted Arrays
a = list(map(int, input("Enter first sorted array: ").split()))
b = list(map(int, input("Enter second sorted array: ").split()))
merged = []
i = 0
j = 0
while i < len(a) and j < len(b):
    if a[i] <= b[j]:
        merged.append(a[i])
        i += 1
    else:
        merged.append(b[j])
        j += 1
merged.extend(a[i:])
merged.extend(b[j:])
n = len(merged)
if n == 0:
    print("Both arrays are empty")
elif n % 2 == 1:
    print("Median:", merged[n // 2])
else:
    median = (merged[n // 2 - 1] + merged[n // 2]) / 2
    print("Median:", median)


#Infosys Python Coding Assignments – Set 6 (10 Advanced Programs)

#1. Count Set Bits in a Number
n = int(input("Enter a number: "))
count = 0
while n > 0:
    count += n & 1
    n >>= 1
print("Number of Set Bits:", count)

#2. Check Whether a Number Is a Power of Two
n = int(input("Enter a number: "))
if n > 0 and (n & (n - 1)) == 0:
    print("Power of Two")
else:
    print("Not a Power of Two")
#3. Find the Single Number Using XOR
arr = list(map(int, input("Enter array: ").split()))
result = 0
for num in arr:
    result ^= num
print("Single Number:", result)

#4. Find GCD Using Euclidean Algorithm
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return abs(a)
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("GCD:", gcd(a, b))
#5. Find All Prime Numbers Using Sieve of Eratosthenes
n = int(input("Enter limit: "))
if n < 2:
    print("No prime numbers")
else:
    prime = [True] * (n + 1)
    prime[0] = prime[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if prime[i]:
            for j in range(i * i, n + 1, i):
                prime[j] = False
    print("Prime Numbers:")
    for i in range(2, n + 1):
        if prime[i]:
            print(i, end=" ")
#6. Find the Minimum Spanning Tree Using Kruskal's Algorithm
n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))
edges = []
for _ in range(e):
    u, v, weight = map(int, input().split())
    edges.append((weight, u, v))
edges.sort()
parent = list(range(n))
rank = [0] * n
def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])
    return parent[x]
def union(a, b):
    root_a = find(a)
    root_b = find(b)
    if root_a == root_b:
        return False
    if rank[root_a] < rank[root_b]:
        parent[root_a] = root_b
    elif rank[root_a] > rank[root_b]:
        parent[root_b] = root_a
    else:
        parent[root_b] = root_a
        rank[root_a] += 1
    return True
mst = []
total = 0
for weight, u, v in edges:
    if union(u, v):
        mst.append((u, v, weight))
        total += weight
        if len(mst) == n - 1:
            break
if len(mst) == n - 1:
    print("Minimum Spanning Tree:")
    for edge in mst:
        print(edge)
    print("Minimum Cost:", total)
else:
    print("Graph is disconnected; MST does not exist")
#7. Dijkstra's Shortest Path Algorithm
import heapq
n = int(input("Enter vertices: "))
e = int(input("Enter edges: "))
graph = [[] for _ in range(n)]
for _ in range(e):
    u, v, weight = map(int, input().split())
    if weight < 0:
        raise ValueError("Negative weights are not allowed")
    graph[u].append((v, weight))
    graph[v].append((u, weight))
source = int(input("Enter source: "))
dist = [float('inf')] * n
dist[source] = 0
pq = [(0, source)]
while pq:
    current_dist, node = heapq.heappop(pq)
    if current_dist != dist[node]:
        continue
    for neighbor, weight in graph[node]:
        new_dist = current_dist + weight
        if new_dist < dist[neighbor]:
            dist[neighbor] = new_dist
            heapq.heappush(pq, (new_dist, neighbor))
for i in range(n):
    print(i, ":", dist[i] if dist[i] != float('inf') else "Unreachable")
#8. Longest Increasing Subsequence (LIS)
arr = list(map(int, input("Enter array: ").split()))
if not arr:
    print("LIS Length: 0")
else:
    dp = [1] * len(arr)
    for i in range(len(arr)):
        for j in range(i):
            if arr[i] > arr[j]:
                dp[i] = max(dp[i], dp[j] + 1)
    print("LIS Length:", max(dp))
#9. Maximum Length of a Chain of Pairs
n = int(input("Enter number of pairs: "))
pairs = []
for _ in range(n):
    a, b = map(int, input().split())
    pairs.append((a, b))
pairs.sort(key=lambda x: x[1])
count = 0
last_end = float('-inf')
selected = []
for start, end in pairs:
    if start > last_end:
        selected.append((start, end))
        last_end = end
        count += 1
print("Selected Pairs:", selected)
print("Maximum Chain Length:", count)
#10. Word Break Problem
s = input("Enter string: ")
words = input("Enter dictionary words: ").split()
word_set = set(words)
n = len(s)
dp = [False] * (n + 1)
dp[0] = True
for i in range(1, n + 1):
    for j in range(i):
        if dp[j] and s[j:i] in word_set:
            dp[i] = True
            break
if dp[n]:
    print("String can be segmented")
else:
    print("String cannot be segmented")