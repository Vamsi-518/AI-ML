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

#Infosys Python Coding Practice – Set 7
#1. Sliding Window Maximum
from collections import deque
def sliding_window_maximum(arr, k):
    dq = deque()
    result = []
    for i in range(len(arr)):
        while dq and dq[0] <= i - k:
            dq.popleft()
        while dq and arr[dq[-1]] <= arr[i]:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            result.append(arr[dq[0]])
    return result
arr = list(map(int, input("Enter array: ").split()))
k = int(input("Enter window size: "))
if 1 <= k <= len(arr):
    print("Maximum values:", sliding_window_maximum(arr, k))
else:
    print("Invalid window size")

#2. Largest Rectangle in Histogram
def largest_rectangle(heights):
    stack = []
    max_area = 0
    for i in range(len(heights) + 1):
        current = heights[i] if i < len(heights) else 0
        while stack and heights[stack[-1]] > current:
            height = heights[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)
    return max_area
heights = list(map(int, input("Enter histogram heights: ").split()))
print("Largest Rectangle:", largest_rectangle(heights))
#3. Merge Overlapping Intervals
def merge_intervals(intervals):
    if not intervals:
        return []
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]
    for start, end in intervals[1:]:
        last = merged[-1]
        if start <= last[1]:
            last[1] = max(last[1], end)
        else:
            merged.append([start, end])
    return merged
n = int(input("Enter number of intervals: "))
intervals = []
for _ in range(n):
    start, end = map(int, input().split())
    intervals.append([start, end])
print("Merged intervals:", merge_intervals(intervals))

#4. Topological Sorting
from collections import deque
def topological_sort(vertices, edges):
    graph = [[] for _ in range(vertices)]
    indegree = [0] * vertices
    for u, v in edges:
        graph[u].append(v)
        indegree[v] += 1
    queue = deque(
        i for i in range(vertices) if indegree[i] == 0
    )
    result = []
    while queue:
        node = queue.popleft()
        result.append(node)
        for neighbor in graph[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
    if len(result) != vertices:
        return None
    return result
vertices = int(input("Enter vertices: "))
edge_count = int(input("Enter number of edges: "))
edges = []
for _ in range(edge_count):
    u, v = map(int, input().split())
    edges.append((u, v))
result = topological_sort(vertices, edges)
if result is None:
    print("Cycle detected. Topological sorting not possible.")
else:
    print("Topological Order:", result)

#5. Minimum Window Substring
from collections import Counter
def minimum_window(s, t):
    if not s or not t:
        return ""
    required = Counter(t)
    window = {}
    left = 0
    formed = 0
    required_count = len(required)
    best_length = float("inf")
    best_start = 0
    for right, char in enumerate(s):
        window[char] = window.get(char, 0) + 1
        if char in required and window[char] == required[char]:
            formed += 1
        while formed == required_count:
            if right - left + 1 < best_length:
                best_length = right - left + 1
                best_start = left
            left_char = s[left]
            window[left_char] -= 1
            if left_char in required and window[left_char] < required[left_char]:
                formed -= 1
            left += 1
    if best_length == float("inf"):
        return ""
    return s[best_start:best_start + best_length]
s = input("Enter main string: ")
t = input("Enter target string: ")
print("Minimum Window:", minimum_window(s, t))

#6. Bellman-Ford Shortest Path
def bellman_ford(vertices, edges, source):
    distance = [float("inf")] * vertices
    distance[source] = 0
    for _ in range(vertices - 1):
        updated = False
        for u, v, weight in edges:
            if distance[u] != float("inf"):
                new_distance = distance[u] + weight
                if new_distance < distance[v]:
                    distance[v] = new_distance
                    updated = True
        if not updated:
            break
    for u, v, weight in edges:
        if distance[u] != float("inf"):
            if distance[u] + weight < distance[v]:
                return None
    return distance
vertices = int(input("Enter vertices: "))
edge_count = int(input("Enter edges: "))
edges = []
for _ in range(edge_count):
    u, v, w = map(int, input().split())
    edges.append((u, v, w))
source = int(input("Enter source vertex: "))
if not 0 <= source < vertices:
    print("Invalid source vertex")
else:
    result = bellman_ford(vertices, edges, source)
    if result is None:
        print("Negative weight cycle detected")
    else:
        print("Shortest distances:", result)

#7. Implement LRU Cache
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("Capacity must be positive")
        self.capacity = capacity
        self.cache = OrderedDict()
    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]
    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)
cache = LRUCache(2)
cache.put(1, 10)
cache.put(2, 20)
print(cache.get(1))
cache.put(3, 30)
print(cache.get(2))
print(cache.get(3))

#8. Trie Data Structure
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
class Trie:
    def __init__(self):
        self.root = TrieNode()
    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
    def search(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end
    def starts_with(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True
trie = Trie()
trie.insert("python")
trie.insert("programming")
trie.insert("program")
print(trie.search("python"))
print(trie.search("program"))
print(trie.starts_with("pro"))
print(trie.search("pro"))

#9. Job Sequencing with Deadlines
def job_sequencing(jobs):
    jobs.sort(key=lambda x: x[2], reverse=True)
    max_deadline = max((job[1] for job in jobs), default=0)
    slots = [None] * (max_deadline + 1)
    total_profit = 0
    selected_jobs = []
    for job_id, deadline, profit in jobs:
        for slot in range(min(deadline, max_deadline), 0, -1):
            if slots[slot] is None:
                slots[slot] = job_id
                total_profit += profit
                selected_jobs.append(job_id)
                break
    return selected_jobs, total_profit
n = int(input("Enter number of jobs: "))
jobs = []
for _ in range(n):
    job_id, deadline, profit = input().split()
    jobs.append((job_id, int(deadline), int(profit)))
selected, profit = job_sequencing(jobs)
print("Selected Jobs:", selected)
print("Maximum Profit:", profit)

#10. Rat in a Maze (10. Rat in a Maze)
def solve_maze(maze):
    n = len(maze)
    if n == 0 or any(len(row) != n for row in maze):
        return None
    if maze[0][0] == 0 or maze[n - 1][n - 1] == 0:
        return None
    solution = [[0] * n for _ in range(n)]
    def backtrack(row, col):
        if row == n - 1 and col == n - 1:
            solution[row][col] = 1
            return True
        if (row < 0 or col < 0 or row >= n or col >= n
                or maze[row][col] == 0
                or solution[row][col] == 1):
            return False
        solution[row][col] = 1
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        for dr, dc in directions:
            if backtrack(row + dr, col + dc):
                return True
        solution[row][col] = 0
        return False
    if backtrack(0, 0):
        return solution
    return None
n = int(input("Enter maze size: "))
maze = []
for _ in range(n):
    maze.append(list(map(int, input().split())))
result = solve_maze(maze)
if result:
    print("Solution:")
    for row in result:
        print(*row)
else:
    print("No path found")


#Infosys Python Coding Practice – Set 8

#1. Maximum Sum Rectangle in a 2D Matrix
def kadane(arr):
    max_sum = current_sum = arr[0]
    for num in arr[1:]:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)
    return max_sum
def maximum_sum_rectangle(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    max_sum = float("-inf")
    for left in range(cols):
        temp = [0] * rows
        for right in range(left, cols):
            for row in range(rows):
                temp[row] += matrix[row][right]
            max_sum = max(max_sum, kadane(temp))
    return max_sum
matrix = [
    [1, 2, -1, -4],
    [-8, -3, 4, 2],
    [3, 8, 10, 1],
    [-4, -1, 1, 7]
]
print("Maximum Rectangle Sum:", maximum_sum_rectangle(matrix))

#2. Unique Paths with Obstacles
def unique_paths(grid):
    rows = len(grid)
    cols = len(grid[0])
    dp = [[0] * cols for _ in range(rows)]
    if grid[0][0] == 1:
        return 0
    dp[0][0] = 1
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == 1:
                dp[i][j] = 0
                continue
            if i > 0:
                dp[i][j] += dp[i - 1][j]
            if j > 0:
                dp[i][j] += dp[i][j - 1]
    return dp[-1][-1]
grid = [
    [0, 0, 0],
    [0, 1, 0],
    [0, 0, 0]
]
print("Unique Paths:", unique_paths(grid))

#3. Partition Equal Subset Sum (Topic: Dynamic Programming, Subsets)
def can_partition(arr):
    total = sum(arr)
    if total % 2 != 0:
        return False
    target = total // 2
    dp = [False] * (target + 1)
    dp[0] = True
    for num in arr:
        for value in range(target, num - 1, -1):
            dp[value] = dp[value] or dp[value - num]
    return dp[target]
arr = list(map(int, input("Enter numbers: ").split()))
print("Can Partition:", can_partition(arr))
#4. Decode Ways (Topic: Dynamic Programming, Strings)
def decode_ways(s):
    if not s or s[0] == "0":
        return 0
    dp = [0] * (len(s) + 1)
    dp[0] = 1
    dp[1] = 1
    for i in range(2, len(s) + 1):
        one_digit = int(s[i - 1:i])
        two_digits = int(s[i - 2:i])
        if 1 <= one_digit <= 9:
            dp[i] += dp[i - 1]
        if 10 <= two_digits <= 26:
            dp[i] += dp[i - 2]
    return dp[-1]
s = input("Enter encoded string: ")
print("Number of Decodings:", decode_ways(s))

#5. Minimum Platforms Required (Topic: Sorting, Greedy Algorithm)
def minimum_platforms(arrivals, departures):
    if not arrivals:
        return 0
    arrivals.sort()
    departures.sort()
    i = 1
    j = 0
    platforms = 1
    maximum = 1
    while i < len(arrivals) and j < len(departures):
        if arrivals[i] <= departures[j]:
            platforms += 1
            i += 1
        else:
            platforms -= 1
            j += 1
        maximum = max(maximum, platforms)
    return maximum
arrivals = [900, 940, 950, 1100, 1500, 1800]
departures = [910, 1200, 1120, 1130, 1900, 2000]
print("Minimum Platforms:", minimum_platforms(arrivals, departures))

#6. Floyd-Warshall Algorithm (Topic: Graph, All-Pairs Shortest Path)
def floyd_warshall(graph):
    n = len(graph)
    distance = [row[:] for row in graph]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if distance[i][k] != float("inf") and distance[k][j] != float("inf"):
                    distance[i][j] = min(
                        distance[i][j],
                        distance[i][k] + distance[k][j]
                    )
    return distance
INF = float("inf")
graph = [
    [0, 5, INF, 10],
    [INF, 0, 3, INF],
    [INF, INF, 0, 1],
    [INF, INF, INF, 0]
]
result = floyd_warshall(graph)
print("Shortest Distance Matrix:")
for row in result:
    print(row)

#7. Strongly Connected Components (Topic: Graph, Kosaraju's Algorithm, DFS)
def strongly_connected_components(vertices, edges):
    graph = [[] for _ in range(vertices)]
    reverse_graph = [[] for _ in range(vertices)]
    for u, v in edges:
        graph[u].append(v)
        reverse_graph[v].append(u)
    visited = [False] * vertices
    stack = []
    def dfs1(node):
        visited[node] = True
        for neighbor in graph[node]:
            if not visited[neighbor]:
                dfs1(neighbor)
        stack.append(node)
    for node in range(vertices):
        if not visited[node]:
            dfs1(node)
    visited = [False] * vertices
    components = []
    def dfs2(node, component):
        visited[node] = True
        component.append(node)
        for neighbor in reverse_graph[node]:
            if not visited[neighbor]:
                dfs2(neighbor, component)
    while stack:
        node = stack.pop()
        if not visited[node]:
            component = []
            dfs2(node, component)
            components.append(component)
    return components
vertices = 5
edges = [
    (1, 0), (0, 2), (2, 1),
    (0, 3), (3, 4)
]
print("Strongly Connected Components:")
for component in strongly_connected_components(vertices, edges):
    print(component)

#8. Lowest Common Ancestor in Binary Tree (Topic: Binary Tree, Recursion)
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
def lowest_common_ancestor(root, p, q):
    if root is None:
        return None
    if root.value == p or root.value == q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left and right:
        return root
    return left if left else right
root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)
result = lowest_common_ancestor(root, 4, 5)
if result:
    print("Lowest Common Ancestor:", result.value)
else:
    print("Ancestor not found")

#9. Segment Tree – Range Sum Query (Topic: Tree, Range Queries)
class SegmentTree:
    def __init__(self, arr):
        self.n = len(arr)
        self.tree = [0] * (4 * self.n)
        self.build(arr, 0, 0, self.n - 1)
    def build(self, arr, node, start, end):
        if start == end:
            self.tree[node] = arr[start]
            return
        mid = (start + end) // 2
        self.build(arr, 2 * node + 1, start, mid)
        self.build(arr, 2 * node + 2, mid + 1, end)
        self.tree[node] = (
            self.tree[2 * node + 1] +
            self.tree[2 * node + 2]
        )
    def query(self, node, start, end, left, right):
        if right < start or end < left:
            return 0
        if left <= start and end <= right:
            return self.tree[node]
        mid = (start + end) // 2
        return (
            self.query(2 * node + 1, start, mid, left, right) +
            self.query(2 * node + 2, mid + 1, end, left, right)
        )
    def range_sum(self, left, right):
        if not (0 <= left <= right < self.n):
            raise ValueError("Invalid range")
        return self.query(0, 0, self.n - 1, left, right)
arr = [1, 3, 5, 7, 9, 11]
st = SegmentTree(arr)
print("Range Sum (1 to 3):", st.range_sum(1, 3))
print("Range Sum (2 to 5):", st.range_sum(2, 5))

#10. Maximum Rectangle of 1s in Binary Matrix (Topic: Matrix, Stack, Dynamic Programming)
def largest_rectangle(heights):
    stack = []
    maximum = 0
    for i in range(len(heights) + 1):
        current = heights[i] if i < len(heights) else 0
        while stack and heights[stack[-1]] > current:
            height = heights[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            maximum = max(maximum, height * width)
        stack.append(i)
    return maximum
def maximal_rectangle(matrix):
    if not matrix:
        return 0
    cols = len(matrix[0])
    if any(len(row) != cols for row in matrix):
        raise ValueError("Matrix must be rectangular")
    heights = [0] * cols
    maximum = 0
    for row in matrix:
        for j in range(cols):
            if row[j] == 1:
                heights[j] += 1
            else:
                heights[j] = 0
        maximum = max(maximum, largest_rectangle(heights))
    return maximum
matrix = [
    [1, 0, 1, 0, 0],
    [1, 0, 1, 1, 1],
    [1, 1, 1, 1, 1],
    [1, 0, 0, 1, 0]
]
print("Maximum Rectangle Area:", maximal_rectangle(matrix))


#Infosys Python Coding Practice – Set 9 10 New Advanced Programs . This set focuses on advanced data structures, algorithms, recursion, and optimization.


#1. Find Kth Largest Element
import heapq
def kth_largest(arr, k):
    if k < 1 or k > len(arr):
        return None
    heap = []
    for num in arr:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]
arr = list(map(int, input("Enter numbers: ").split()))
k = int(input("Enter k: "))
result = kth_largest(arr, k)
print("Kth Largest Element:", result)
#2. Find Median from a Data Stream
import heapq
class MedianFinder:
    def __init__(self):
        self.small = []  # Max heap using negative values
        self.large = []  # Min heap
    def add_number(self, num):
        heapq.heappush(self.small, -num)
        heapq.heappush(self.large, -heapq.heappop(self.small))
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))
    def find_median(self):
        if len(self.small) > len(self.large):
            return -self.small[0]
        return (-self.small[0] + self.large[0]) / 2
finder = MedianFinder()
numbers = [5, 15, 1, 3]
for num in numbers:
    finder.add_number(num)
    print("Current Median:", finder.find_median())
#3. Find Bridges in an Undirected Graph
def find_bridges(vertices, edges):
    graph = [[] for _ in range(vertices)]
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    discovery = [-1] * vertices
    low = [0] * vertices
    timer = 0
    bridges = []
    def dfs(node, parent):
        nonlocal timer
        discovery[node] = low[node] = timer
        timer += 1
        for neighbor in graph[node]:
            if neighbor == parent:
                continue
            if discovery[neighbor] == -1:
                dfs(neighbor, node)
                low[node] = min(low[node], low[neighbor])
                if low[neighbor] > discovery[node]:
                    bridges.append((node, neighbor))
            else:
                low[node] = min(low[node], discovery[neighbor])
    for node in range(vertices):
        if discovery[node] == -1:
            dfs(node, -1)
    return bridges
vertices = 5
edges = [(0, 1), (1, 2), (2, 0), (1, 3), (3, 4)]
print("Bridges:", find_bridges(vertices, edges))
#4. Articulation Points in a Graph
def articulation_points(vertices, edges):
    graph = [[] for _ in range(vertices)]
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    discovery = [-1] * vertices
    low = [0] * vertices
    parent = [-1] * vertices
    result = set()
    timer = 0
    def dfs(node):
        nonlocal timer
        discovery[node] = low[node] = timer
        timer += 1
        children = 0
        for neighbor in graph[node]:
            if discovery[neighbor] == -1:
                parent[neighbor] = node
                children += 1
                dfs(neighbor)
                low[node] = min(low[node], low[neighbor])
                if parent[node] == -1 and children > 1:
                    result.add(node)
                if parent[node] != -1 and low[neighbor] >= discovery[node]:
                    result.add(node)
            elif neighbor != parent[node]:
                low[node] = min(low[node], discovery[neighbor])
    for node in range(vertices):
        if discovery[node] == -1:
            dfs(node)
    return sorted(result)
vertices = 5
edges = [(0, 1), (1, 2), (2, 0), (1, 3), (3, 4)]
print("Articulation Points:", articulation_points(vertices, edges))
#5. Wildcard Pattern Matching
def wildcard_matching(text, pattern):
    m = len(text)
    n = len(pattern)
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True
    for j in range(1, n + 1):
        if pattern[j - 1] == '*':
            dp[0][j] = dp[0][j - 1]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if pattern[j - 1] == '*':
                dp[i][j] = dp[i][j - 1] or dp[i - 1][j]
            elif pattern[j - 1] == '?' or text[i - 1] == pattern[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
    return dp[m][n]
text = input("Enter text: ")
pattern = input("Enter pattern: ")
print("Pattern Matches:", wildcard_matching(text, pattern))
#6. Count Inversions in an Array
def merge_count(arr):
    if len(arr) <= 1:
        return arr, 0
    mid = len(arr) // 2
    left, left_count = merge_count(arr[:mid])
    right, right_count = merge_count(arr[mid:])
    merged = []
    i = j = 0
    count = left_count + right_count
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            count += len(left) - i
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged, count
arr = list(map(int, input("Enter array: ").split()))
_, inversions = merge_count(arr)
print("Inversion Count:", inversions)
#7. Maximum XOR of Two Numbers
def maximum_xor(nums):
    if len(nums) < 2:
        return 0
    maximum = 0
    mask = 0
    for bit in range(max(nums).bit_length() - 1, -1, -1):
        mask |= (1 << bit)
        prefixes = {num & mask for num in nums}
        candidate = maximum | (1 << bit)
        if any((candidate ^ prefix) in prefixes for prefix in prefixes):
            maximum = candidate
    return maximum
arr = list(map(int, input("Enter numbers: ").split()))
if any(num < 0 for num in arr):
    print("Please enter non-negative integers")
else:
    print("Maximum XOR:", maximum_xor(arr))
#8. Burst Balloons (Interval Dynamic Programming)
def max_coins(nums):
    values = [1] + nums + [1]
    n = len(values)
    dp = [[0] * n for _ in range(n)]
    for length in range(2, n):
        for left in range(n - length):
            right = left + length
            for last in range(left + 1, right):
                coins = (
                    values[left] *
                    values[last] *
                    values[right]
                )
                coins += dp[left][last] + dp[last][right]
                dp[left][right] = max(
                    dp[left][right],
                    coins
                )
    return dp[0][n - 1]
nums = list(map(int, input("Enter balloon values: ").split()))
print("Maximum Coins:", max_coins(nums))
#9. Regular Expression Matching(Topic: Dynamic Programming, String Algorithms)
def regex_match(text, pattern):
    m = len(text)
    n = len(pattern)
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True
    for j in range(2, n + 1):
        if pattern[j - 1] == '*':
            dp[0][j] = dp[0][j - 2]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if pattern[j - 1] == '*':
                dp[i][j] = dp[i][j - 2]
                previous = pattern[j - 2]
                if previous == '.' or previous == text[i - 1]:
                    dp[i][j] |= dp[i - 1][j]
            elif pattern[j - 1] == '.' or pattern[j - 1] == text[i - 1]:
                dp[i][j] = dp[i - 1][j - 1]
    return dp[m][n]
text = input("Enter text: ")
pattern = input("Enter pattern: ")
print("Regex Match:", regex_match(text, pattern))
#10. Maximum Profit with at Most Two Stock Transactions
def max_profit(prices):
    if not prices:
        return 0
    buy1 = float("-inf")
    buy2 = float("-inf")
    sell1 = 0
    sell2 = 0
    for price in prices:
        buy1 = max(buy1, -price)
        sell1 = max(sell1, buy1 + price)
        buy2 = max(buy2, sell1 - price)
        sell2 = max(sell2, buy2 + price)
    return sell2
prices = list(map(int, input("Enter stock prices: ").split()))
print("Maximum Profit:", max_profit(prices))

#Infosys Python Coding Practice – Set 10

#1. Find K Closest Elements
def k_closest(arr, k, x):
    left, right = 0, len(arr) - k
    while left < right:
        mid = (left + right) // 2
        if x - arr[mid] > arr[mid + k] - x:
            left = mid + 1
        else:
            right = mid
    return arr[left:left + k]
arr = list(map(int, input("Enter sorted array: ").split()))
k = int(input("Enter k: "))
x = int(input("Enter target: "))
if 1 <= k <= len(arr):
    print("K Closest Elements:", k_closest(arr, k, x))
else:
    print("Invalid k")
#2. Find All Duplicate Numbers
def find_duplicates(arr):
    frequency = {}
    for num in arr:
        frequency[num] = frequency.get(num, 0) + 1
    return [num for num, count in frequency.items() if count > 1]
arr = list(map(int, input("Enter numbers: ").split()))
print("Duplicate Numbers:", find_duplicates(arr))
#3. Find the Celebrity in a Party
def find_celebrity(matrix):
    n = len(matrix)
    if n == 0:
        return -1
    candidate = 0
    for i in range(1, n):
        if matrix[candidate][i] == 1:
            candidate = i
    for i in range(n):
        if i != candidate:
            if matrix[candidate][i] == 1 or matrix[i][candidate] == 0:
                return -1
    return candidate
matrix = [
    [0, 1, 1],
    [0, 0, 0],
    [0, 1, 0]
]
result = find_celebrity(matrix)
if result == -1:
    print("No Celebrity Found")
else:
    print("Celebrity Index:", result)
#4. Find Minimum Cost to Connect Ropes
import heapq
def minimum_cost(ropes):
    if len(ropes) <= 1:
        return 0
    heapq.heapify(ropes)
    total_cost = 0
    while len(ropes) > 1:
        first = heapq.heappop(ropes)
        second = heapq.heappop(ropes)
        cost = first + second
        total_cost += cost
        heapq.heappush(ropes, cost)
    return total_cost
ropes = list(map(int, input("Enter rope lengths: ").split()))
if any(length < 0 for length in ropes):
    print("Rope lengths must be non-negative")
else:
    print("Minimum Cost:", minimum_cost(ropes))
#5. Find Minimum Number of Refueling Stops
import heapq
def min_refuel_stops(target, start_fuel, stations):
    stations = sorted(stations)
    max_heap = []
    fuel = start_fuel
    previous = 0
    stops = 0
    for position, capacity in stations + [(target, 0)]:
        fuel -= position - previous
        while fuel < 0 and max_heap:
            fuel += -heapq.heappop(max_heap)
            stops += 1
        if fuel < 0:
            return -1
        heapq.heappush(max_heap, -capacity)
        previous = position
    return stops
target = int(input("Enter target distance: "))
start_fuel = int(input("Enter starting fuel: "))
n = int(input("Enter number of stations: "))
stations = []
for _ in range(n):
    position, fuel = map(int, input().split())
    stations.append((position, fuel))
print("Minimum Refueling Stops:",
      min_refuel_stops(target, start_fuel, stations))
#6. Minimum Insertions to Make a String Palindrome
def minimum_insertions(s):
    n = len(s)
    reversed_s = s[::-1]
    dp = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if s[i - 1] == reversed_s[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                dp[i][j] = max(
                    dp[i - 1][j],
                    dp[i][j - 1]
                )
    return n - dp[n][n]
s = input("Enter a string: ")
print("Minimum Insertions:", minimum_insertions(s))
#7. Word Search in a 2D Grid
def word_exists(board, word):
    if not word:
        return True
    rows = len(board)
    if rows == 0:
        return False
    cols = len(board[0])
    if any(len(row) != cols for row in board):
        return False
    def dfs(row, col, index):
        if index == len(word):
            return True
        if (row < 0 or col < 0 or
                row >= rows or col >= cols or
                board[row][col] != word[index]):
            return False
        char = board[row][col]
        board[row][col] = "#"
        found = (
            dfs(row + 1, col, index + 1) or
            dfs(row - 1, col, index + 1) or
            dfs(row, col + 1, index + 1) or
            dfs(row, col - 1, index + 1)
        )
        board[row][col] = char
        return found
    for i in range(rows):
        for j in range(cols):
            if dfs(i, j, 0):
                return True
    return False
board = [
    ["A", "B", "C", "E"],
    ["S", "F", "C", "S"],
    ["A", "D", "E", "E"]
]
word = input("Enter word to search: ")
print("Word Exists:", word_exists(board, word))
#8. Find Peak Element
def find_peak(arr):
    left = 0
    right = len(arr) - 1
    while left < right:
        mid = (left + right) // 2
        if arr[mid] < arr[mid + 1]:
            left = mid + 1
        else:
            right = mid
    return left
arr = list(map(int, input("Enter array: ").split()))
if not arr:
    print("Array is empty")
else:
    index = find_peak(arr)
    print("Peak Index:", index)
    print("Peak Element:", arr[index])
#9. Count Smaller Elements After Each Element
def count_smaller(nums):
    n = len(nums)
    result = [0] * n
    indexed = list(enumerate(nums))
    def merge_sort(items):
        if len(items) <= 1:
            return items
        mid = len(items) // 2
        left = merge_sort(items[:mid])
        right = merge_sort(items[mid:])
        merged = []
        i = j = 0
        smaller_count = 0
        while i < len(left) and j < len(right):
            if left[i][1] <= right[j][1]:
                result[left[i][0]] += smaller_count
                merged.append(left[i])
                i += 1
            else:
                smaller_count += 1
                merged.append(right[j])
                j += 1
        while i < len(left):
            result[left[i][0]] += smaller_count
            merged.append(left[i])
            i += 1
        merged.extend(right[j:])
        return merged
    merge_sort(indexed)
    return result
arr = list(map(int, input("Enter array: ").split()))
print("Smaller Elements Count:", count_smaller(arr))
#10. Implement LFU Cache Topic: Hashing, Frequency Counting, Ordered Dictionary
from collections import defaultdict, OrderedDict
class LFUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.values = {}
        self.frequencies = {}
        self.groups = defaultdict(OrderedDict)
        self.min_frequency = 0
    def get(self, key):
        if key not in self.values:
            return -1
        self._update_frequency(key)
        return self.values[key]
    def put(self, key, value):
        if self.capacity <= 0:
            return
        if key in self.values:
            self.values[key] = value
            self._update_frequency(key)
            return
        if len(self.values) >= self.capacity:
            key_to_remove, _ = self.groups[
                self.min_frequency
            ].popitem(last=False)
            del self.values[key_to_remove]
            del self.frequencies[key_to_remove]
        self.values[key] = value
        self.frequencies[key] = 1
        self.groups[1][key] = None
        self.min_frequency = 1
    def _update_frequency(self, key):
        frequency = self.frequencies[key]
        del self.groups[frequency][key]
        if not self.groups[frequency] and self.min_frequency == frequency:
            self.min_frequency += 1
        new_frequency = frequency + 1
        self.frequencies[key] = new_frequency
        self.groups[new_frequency][key] = None
cache = LFUCache(2)
cache.put(1, 10)
cache.put(2, 20)
print(cache.get(1))
cache.put(3, 30)
print(cache.get(2))
print(cache.get(3))
print(cache.get(1))
"""
#set 12
"""
#merge over lapping intervals
n =int(input())
intervals=[]
for i in range(n):
    start,end=map(int,input().split())
    intervals.append([start,end])

intervals.sort()
results=[]
for start,end in intervals:
    if not results or results[-1][1]<start:
        results.append([start,end])
    else:
        results[-1][1]=max(results[-1][1],end)  
for start,end in results:
    print(start,end)
"""
"""
#minimum number of platforms required
def min_platforms(arrivals,departures):
    arrivals.sort()
    departures.sort()
    platforms=1
    max_platforms=1
    i=1
    j=0
    while i<len(arrivals) and j<len(departures):
        if arrivals[i]<=departures[j]:
            platforms+=1
            i+=1
        else:
            platforms-=1
            j+=1
        max_platforms=max(max_platforms,platforms)
        return max_platforms
arrivals=[900,940,950,1100,1500,1800] 
"""
"""
#minimum operations to convert a string
def edit_distance(str1,str2):
    m=len(str1)
    n=len(str2)
    dp=[[0]*(n+1) for _ in range(m+1)]
    for i in range(m+1):
        for j in range(n+1):
            if i==0:
                dp[i][j]=j
            elif j==0:
                dp[i][j]=i
            elif str1[i-1]==str2[j-1]:
                dp[i][j]=dp[i-1][j-1]
            else:
                dp[i][j]=1+min(dp[i-1][j],dp[i][j-1],dp[i-1][j-1])
    return dp[m][n]
str1=input("Enter first string: ")
str2=input("Enter second string: ")
print("Minimum Operations:", edit_distance(str1,str2))
"""
"""
#longest increasing subsequence
from bisect import bisect_left
def longest_increasing_subsequence(arr):
    dp = []
    for num in arr:
        pos = bisect_left(dp,num)
        if pos == len(dp):
            dp.append(num)
    return len(dp)
n=int(input("Enter number of elements: "))
arr=list(map(int,input("Enter elements: ").split()))
print("Length of Longest Increasing Subsequence:", longest_increasing_subsequence(arr))
"""
"""
#maximum  profit from multiple transactions
def max_profit(prices):
    profit=0
    for i in range(1,len(prices)):
        if prices[i]>prices[i-1]:
            profit+=prices[i]-prices[i-1]
            return profit
n=int(input())
prices=list(map(int,input().split()))
print("Maximum Profit:",max_profit(prices))
"""
"""

#Banking management System
#create bank account,despoit,withdraw,check balance,transfer money, transaction history
class BankAccount:
    def __init__(self, account_number, account_holder):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = 0
        self.transaction_history = []
    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.balance += amount
        self.transaction_history.append(f"Deposited: {amount}")
    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return
        if amount > self.balance:
            print("Insufficient balance.")
            return
        self.balance -= amount
        self.transaction_history.append(f"Withdrew: {amount}")  
    def check_balance(self):
        return self.balance
    def transfer(self, amount, recipient_account):
            if amount <= 0:
                print("Transfer amount must be positive.")
                return
            if amount >self.balance:
                print("Insufficient balance for transfer.")
                return
            self.balance -= amount
            recipient_account.balance += amount
            self.transaction_history.append(f"Transferred: {amount} to {recipient_account.account_number}")
            recipient_account.transaction_history.append(f"Received: {amount} from {self.account_number}")
            def get_transaction_history(self):
                return self.transaction_history
account1 = BankAccount("123456", "vamsi")
account2 = BankAccount("654321", "naga")
account3 = BankAccount("789012", "sai")
account4 = BankAccount("345678", "kumar")
account1.deposit(100000)
account1.withdraw(20000)
account2.deposit(50000)
account3.deposit(100000)
account4.deposit(50000)
account1.transfer(30000, account2)
account2.deposit(5000)
account3.withdraw(22222)
account4.withdraw(16500)
print("Account 1 Balance:", account1.check_balance())
print("Account 2 Balance:", account2.check_balance())
print("Account 3 Balance:", account3.check_balance())
print("Account 4 Balance:", account4.check_balance())
print("Account 1 Transaction History:", account1.transaction_history)
print("Account 2 Transaction History:", account2.transaction_history)
print("Account 3 Transaction History:", account3.transaction_history)
print("Account 4 Transaction History:", account4.transaction_history)
"""
"""

#largest commom sequence
text1 = input().strip()
text2 = input().strip()

n=len(text1)
m=len(text2)
previous =  [[0]*(m+1) for _ in range(n+1)]
for i in range(1,n+1):
    current = [0]*(m+1)
    for j in range(1,m+1):
        if text1[i-1]==text2[j-1]:
            current[j]=1+previous[j-1]
        else:
            current[j]=max(previous[j],current[j-1])
    previous=current
print("Length of Longest Common Subsequence:", previous[m])
"""
"""
#triangle minimum path sum with one jump
n=int(input())
grid = []
for i in range(n):
    row = list(map(int, input().split()))
    grid.append(row)
INF =float("inf")
dp0 = [[INF]*(n+1) for _ in range(n+1)]
dp1 = [[INF]*(n+1) for _ in range(n+1)]
dp0[0][0] = grid[0][0]
for i in range(n):
    for j in range(i+1):
        if i+1<n:
            dp0[i+1][j] = min(dp0[i+1][j], dp0[i][j]+grid[i+1][j])
            dp0[i+1][j+1] = min(dp0[i+1][j+1], dp0[i][j]+grid[i+1][j+1])
        if i+2<n:
            dp1[i+2][j] = min(dp1[i+2][j], dp0[i][j]+grid[i+2][j])
            dp1[i+2][j+1] = min(dp1[i+2][j+1], dp0[i][j]+grid[i+2][j+1])
    result = min(min(dp0[n-1]), min(dp1[n-1]))
print("Minimum Path Sum with One Jump:", result)
"""
"""
#Quantum core  parity
MOD = 10**9+7
n = int(input())
dp = [[0,0] for _ in range(2)]
dp[0][0]=1
dp[0][1]=1
dp[1][0]=1
for i in range(1,n):
    new=[[0,0] for _ in range(2)]
    for last in range(2):
        for parity in range(2):
            ways=dp[last][parity]
            if last==0:
                new[1][parity]=(
                    new[1][parity]+ways
                ) % MOD
                new[0][1-parity]=(
                    new[0][1-parity]+ways
                )% MOD
                new[0][parity]=(
                    new[0][parity]+ways
                ) % MOD
dp = new
answer = (dp[0][0] + dp [1][0]%MOD)
"""
"""
#employee payroll management
class employee:
    def __init__(self,emp_id,name,basic_salary):
        self.emp_id=emp_id
        self.name=name
        self.basic_salary=basic_salary
    def calculator_salary(self):
        hra =self.basic_salary*0.20
        da =self.basic_salary*0.10
        pf =self.basic_salary*0.12
        gross=self.basic_salary+hra+da
        net=gross-pf
        return gross, net, pf
    def display(self):
        gross,pf,net=self.calculator_salary()
        print("/n emp id:",self.emp_id)
        print("name:",self.name)
        print("basic salary:",self.basic_salary)
        print("gross salary:",self.gross)
        print("PF",pf)
        print("net salary:",net)
employees = []
n = int(input("Number of employees: "))
for i in range(n):
    emp_id = input("Employee ID: ")
    name = input("Employee Name: ")
    salary = float(input("Basic Salary: "))
    if salary < 0:
        print("Invalid salary")
        continue
    employees.append(employee(emp_id, name, salary))
for employee in employees:
    employee.display()
"""
"""
#online ticket booking

class ticketbooking:
    def __init__(self,total_seats):
        self.total_seats=total_seats
        self.bookings={}
    def book(self, name, seats):
        if seats <=0:
            print("Invalid seat count")
            return
        booked = sum(self.bookings.values())
        available=self.total_seats - booked
        if seats > available:
            print("Not enough seats")
            return
        self.bookings[name] = self.bookings.get(name,0)+seats
        print("booking successful")

    def cancel(self, name):
        if name not in self .bookings:
            print("booking not found")
        else:
            del self.bookings[name]
            print("booking cancelled")
    def display(self):
        booked = sum(self.bookings.values())
        print("Total Seats:", self.total_seats)
        print("Booked Seats:", booked)
        print("Available Seats:", self.total_seats - booked)
        for name, seats in self.bookings.items():
            print(name, "-", seats) 
system = ticketbooking(100)
while True:
    print("\n1.book ticket")
    print("2.cancel booking")
    print("3.view details")
    print("4.exit")

    choice =input("choice: ")
    if choice =="1":
        name=input("passenger name:")
        seats=int(input("number of seats:"))
        system.book(name,seats)
    elif choice =="2":
        name=input("passenger name:")
        system.cancel(name)
    elif choice =="3":
        system.display()
    elif choice =="4":
        break
    else:
        print("Invalid choice")
"""
"""

#ATM simulation

balance = 100000
correct_pin = "2158"
attempts =2
while attempts > 0:
    pin = input("Enter PIN:")
    if pin == correct_pin:
        print("Login successful")
        break
    attempts -=1
    print("Incorrect PIN. Attempts left:", attempts)
else:
    print("card blocked")
    raise SystemExit
while True:
    print("\n1.checkbalance")
    print("2.deposit")
    print("3.withdraw")
    print("4.Exit")
    choice = input("Choice: ")
    if choice == "1":
        print("Balance:", balance)
    elif choice == "2":
        amount = float(input("Deposit amount: "))
        if amount > 0:
            balance += amount
            print("Deposit successful")
        else:
            print("Invalid amount")
    elif choice == "3":
        amount = float(input("Withdrawal amount: "))
        if amount <= 0:
            print("Invalid amount")
        elif amount > balance:
            print("Insufficient balance")
        else:
            balance -= amount
            print("Collect your cash")
    elif choice == "4":
        print("Thank you")
        break
    else:
        print("Invalid option")
"""
"""
#armstrong number
def is_armstrong(n):
    if n<0:
        return False
    original=n
    digit=len(str())
    total=0
    while n>0:
        digit=n%10
        total += digit ** digit 
        n//=10
    return total == original
n=int(input())
if is_armstrong(n):
    print("Not a Armstrong number")
else:
    print("Armstrong number")
"""
"""
#matrix spiral traversal
n, m = map(int, input().split())
matrix = [
    list(map(int, input().split()))
    for _ in range(n)
]
top, bottom = 0, n - 1
left, right = 0, m - 1
result = []
while top <= bottom and left <= right:
    for j in range(left, right + 1):
        result.append(matrix[top][j])
    top += 1
    for i in range(top, bottom + 1):
        result.append(matrix[i][right])
    right -= 1
    if top <= bottom:
        for j in range(right, left - 1, -1):
            result.append(matrix[bottom][j])
        bottom -= 1
    if left <= right:
        for i in range(bottom, top - 1, -1):
            result.append(matrix[i][left])
        left += 1
print(*result)
"""

#employee performance and ranking system
n, k=map(int, input().split())
employees =[]
for _ in range(n):
    data = input().split()
    emp_id= data[0]
    name = data[1]
    marks=list(map(int,data[2:]))
    if len(marks) !=3 or any(x < 0 or x > 100 for x in marks):
        continue
    total =sum(marks)
    percentage=total/3
    employees.append(
        (name, total,percentage)
   )
employees.sort(key=lambda x:(-x[1],x[0]))
for rank,employee in enumerate(employees[:k],1):
    name, total, percentage = employee
    print(f"Rank {rank}:{name}{total}{percentage:.2f}")


#Infosys Python Coding Practice – Set 13 (121–130)

#1. Longest Bitonic Subsequence
def longest_bitonic(arr):
    n = len(arr)
    inc = [1] * n
    dec = [1] * n
    for i in range(n):
        for j in range(i):
            if arr[j] < arr[i]:
                inc[i] = max(inc[i], inc[j] + 1)
    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n):
            if arr[j] < arr[i]:
                dec[i] = max(dec[i], dec[j] + 1)
    return max((inc[i] + dec[i] - 1 for i in range(n)), default=0)
arr = list(map(int, input("Enter numbers: ").split()))
print("Longest bitonic subsequence:", longest_bitonic(arr))

#2. Minimum Cost to Cut a Stick
def min_cost_cut(length, cuts):
    cuts = sorted([0] + cuts + [length])
    n = len(cuts)
    dp = [[0] * n for _ in range(n)]
    for gap in range(2, n):
        for i in range(n - gap):
            j = i + gap
            dp[i][j] = float("inf")
            for k in range(i + 1, j):
                cost = (
                    dp[i][k] + dp[k][j]
                    + cuts[j] - cuts[i]
                )
                dp[i][j] = min(dp[i][j], cost)
    return dp[0][n - 1]
length = int(input("Enter stick length: "))
cuts = list(map(int, input("Enter cut positions: ").split()))
print("Minimum cutting cost:", min_cost_cut(length, cuts))

#3. Count Ways to Reach a Given Score
def count_ways(score):
    moves = [3, 5, 10]
    dp = [0] * (score + 1)
    dp[0] = 1
    for move in moves:
        for i in range(move, score + 1):
            dp[i] += dp[i - move]
    return dp[score]
score = int(input("Enter target score: "))
print("Number of ways:", count_ways(score))
#4. Maximum XOR Subarray
def maximum_xor_subarray(arr):
    max_xor = 0
    prefix_xor = 0
    prefixes = {0}
    for num in arr:
        prefix_xor ^= num
        for previous in prefixes:
            max_xor = max(max_xor, prefix_xor ^ previous)
        prefixes.add(prefix_xor)
    return max_xor
arr = list(map(int, input("Enter numbers: ").split()))
print("Maximum XOR:", maximum_xor_subarray(arr))
#5. Smallest Missing Positive Number
def smallest_missing_positive(arr):
    n = len(arr)
    for i in range(n):
        while (
            1 <= arr[i] <= n
            and arr[arr[i] - 1] != arr[i]
        ):
            correct_index = arr[i] - 1
            arr[i], arr[correct_index] = (
                arr[correct_index], arr[i]
            )
    for i in range(n):
        if arr[i] != i + 1:
            return i + 1
    return n + 1
arr = list(map(int, input("Enter numbers: ").split()))
print("Smallest missing positive:", smallest_missing_positive(arr))
#6. Minimum Jumps to Reach the End
def min_jumps(arr):
    n = len(arr)
    if n <= 1:
        return 0
    if arr[0] == 0:
        return -1
    jumps = 0
    current_end = 0
    farthest = 0
    for i in range(n - 1):
        farthest = max(farthest, i + arr[i])
        if i == current_end:
            if farthest == current_end:
                return -1
            jumps += 1
            current_end = farthest
            if current_end >= n - 1:
                return jumps
    return -1
arr = list(map(int, input("Enter jump values: ").split()))
print("Minimum jumps:", min_jumps(arr))
#7. Count Palindromic Subsequences
def count_palindromes(s):
    n = len(s)
    if n == 0:
        return 0
    dp = [[0] * n for _ in range(n)]
    for i in range(n):
        dp[i][i] = 1
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j]:
                dp[i][j] = (
                    dp[i + 1][j] + dp[i][j - 1] + 1
                )
            else:
                dp[i][j] = (
                    dp[i + 1][j] + dp[i][j - 1]
                    - dp[i + 1][j - 1]
                )
    return dp[0][n - 1]
s = input("Enter a string: ")
print("Palindromic subsequences:", count_palindromes(s))
#8. Minimum Swaps to Sort an Array
def minimum_swaps(arr):
    n = len(arr)
    indexed = sorted(
        [(value, index) for index, value in enumerate(arr)]
    )
    visited = [False] * n
    swaps = 0
    for i in range(n):
        if visited[i] or indexed[i][1] == i:
            continue
        cycle_size = 0
        j = i
        while not visited[j]:
            visited[j] = True
            j = indexed[j][1]
            cycle_size += 1
        swaps += cycle_size - 1
    return swaps
arr = list(map(int, input("Enter numbers: ").split()))
print("Minimum swaps:", minimum_swaps(arr))
#9. Implement Deque Using a Circular Array
class Deque:
    def __init__(self, capacity):
        self.capacity = capacity
        self.arr = [None] * capacity
        self.front = -1
        self.rear = -1
        self.size = 0
    def is_empty(self):
        return self.size == 0
    def is_full(self):
        return self.size == self.capacity
    def insert_front(self, value):
        if self.is_full():
            print("Deque is full")
            return
        if self.is_empty():
            self.front = self.rear = 0
        else:
            self.front = (self.front - 1) % self.capacity
        self.arr[self.front] = value
        self.size += 1
    def insert_rear(self, value):
        if self.is_full():
            print("Deque is full")
            return
        if self.is_empty():
            self.front = self.rear = 0
        else:
            self.rear = (self.rear + 1) % self.capacity
        self.arr[self.rear] = value
        self.size += 1
    def delete_front(self):
        if self.is_empty():
            print("Deque is empty")
            return
        value = self.arr[self.front]
        self.arr[self.front] = None
        self.size -= 1
        if self.is_empty():
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.capacity
        return value
    def delete_rear(self):
        if self.is_empty():
            print("Deque is empty")
            return
        value = self.arr[self.rear]
        self.arr[self.rear] = None
        self.size -= 1
        if self.is_empty():
            self.front = self.rear = -1
        else:
            self.rear = (self.rear - 1) % self.capacity
        return value
    def display(self):
        result = []
        for i in range(self.size):
            index = (self.front + i) % self.capacity
            result.append(self.arr[index])
        print("Deque:", result)
capacity = int(input("Enter deque capacity: "))
dq = Deque(capacity)

while True:
    print("\n1.Insert Front")
    print("2.Insert Rear")
    print("3.Delete Front")
    print("4.Delete Rear")
    print("5.Display")
    print("6.Exit")
    choice = int(input("Enter choice: "))
    if choice == 1:
        value = int(input("Enter value: "))
        dq.insert_front(value)
    elif choice == 2:
        value = int(input("Enter value: "))
        dq.insert_rear(value)
    elif choice == 3:
        print("Deleted:", dq.delete_front())
    elif choice == 4:
        print("Deleted:", dq.delete_rear())
    elif choice == 5:
        dq.display()
    elif choice == 6:
        break
    else:
        print("Invalid choice")
#10. Dinic's Algorithm – Maximum Flow
from collections import deque
class Dinic:
    def __init__(self, n):
        self.n = n
        self.graph = [[] for _ in range(n)]
        self.level = [-1] * n
        self.pointer = [0] * n
    def add_edge(self, u, v, capacity):
        forward = [v, capacity, None]
        backward = [u, 0, forward]
        forward[2] = backward
        self.graph[u].append(forward)
        self.graph[v].append(backward)
    def bfs(self, source, sink):
        self.level = [-1] * self.n
        queue = deque([source])
        self.level[source] = 0
        while queue:
            u = queue.popleft()
            for edge in self.graph[u]:
                v, capacity, reverse = edge
                if capacity > 0 and self.level[v] == -1:
                    self.level[v] = self.level[u] + 1
                    queue.append(v)
        return self.level[sink] != -1
    def dfs(self, u, sink, flow):
        if u == sink:
            return flow
        while self.pointer[u] < len(self.graph[u]):
            edge = self.graph[u][self.pointer[u]]
            v, capacity, reverse = edge
            if capacity > 0 and self.level[v] == self.level[u] + 1:
                pushed = self.dfs(v, sink, min(flow, capacity))
                if pushed > 0:
                    edge[1] -= pushed
                    reverse[1] += pushed
                    return pushed
            self.pointer[u] += 1
        return 0
    def max_flow(self, source, sink):
        if source == sink:
            return 0
        total_flow = 0
        INF = float("inf")
        while self.bfs(source, sink):
            self.pointer = [0] * self.n
            while True:
                pushed = self.dfs(source, sink, INF)
                if pushed == 0:
                    break
                total_flow += pushed
        return total_flow
n, m = map(int, input("Enter vertices and edges: ").split())
dinic = Dinic(n)
for _ in range(m):
    u, v, capacity = map(int, input().split())
    dinic.add_edge(u, v, capacity)
source, sink = map(int, input("Enter source and sink: ").split())
print("Maximum flow:", dinic.max_flow(source, sink))
