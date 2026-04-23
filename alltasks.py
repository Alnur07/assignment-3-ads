from collections import deque

# ---------- Task 1 ----------
def twoSum(nums, target):
    hashmap = {}
    for i, num in enumerate(nums):
        diff = target - num
        if diff in hashmap:
            return [hashmap[diff], i]
        hashmap[num] = i


# ---------- Task 2 ----------
def firstUniqChar(s):
    count = {}
    for ch in s:
        count[ch] = count.get(ch, 0) + 1
    
    for i, ch in enumerate(s):
        if count[ch] == 1:
            return i
    return -1


# ---------- Task 3 ----------
def isIsomorphic(s, t):
    map_s_t = {}
    map_t_s = {}
    
    for a, b in zip(s, t):
        if a in map_s_t and map_s_t[a] != b:
            return False
        if b in map_t_s and map_t_s[b] != a:
            return False
        
        map_s_t[a] = b
        map_t_s[b] = a
    
    return True


# ---------- Task 4 ----------
def isHappy(n):
    seen = set()
    
    while n != 1:
        if n in seen:
            return False
        seen.add(n)
        
        n = sum(int(d)**2 for d in str(n))
    
    return True


# ---------- Tree Node ----------
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ---------- Task 5 ----------
def levelOrder(root):
    if not root:
        return []
    
    result = []
    queue = deque([root])
    
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        result.append(level)
    
    return result


# ---------- Task 6 ----------
def maxDepth(root):
    if not root:
        return 0
    return 1 + max(maxDepth(root.left), maxDepth(root.right))


# ---------- Task 7 ----------
def isSymmetric(root):
    def isMirror(t1, t2):
        if not t1 and not t2:
            return True
        if not t1 or not t2:
            return False
        return (t1.val == t2.val and
                isMirror(t1.left, t2.right) and
                isMirror(t1.right, t2.left))
    
    return isMirror(root, root)


# ---------- Task 8 ----------
def longestConsecutive(root):
    def dfs(node, parent_val, length):
        if not node:
            return length
        
        if node.val == parent_val + 1:
            length += 1
        else:
            length = 1
        
        left = dfs(node.left, node.val, length)
        right = dfs(node.right, node.val, length)
        
        return max(length, left, right)
    
    if not root:
        return 0
    
    return dfs(root, root.val - 1, 0)


# ---------- Task 9 ----------
def sortColors(nums):
    left, i, right = 0, 0, len(nums) - 1
    
    while i <= right:
        if nums[i] == 0:
            nums[left], nums[i] = nums[i], nums[left]
            left += 1
            i += 1
        elif nums[i] == 2:
            nums[right], nums[i] = nums[i], nums[right]
            right -= 1
        else:
            i += 1


# ---------- Task 10 ----------
def quickSort(nums):
    def sort(left, right):
        if left >= right:
            return
        
        pivot = nums[right]
        i = left
        
        for j in range(left, right):
            if nums[j] < pivot:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
        
        nums[i], nums[right] = nums[right], nums[i]
        
        sort(left, i - 1)
        sort(i + 1, right)
    
    sort(0, len(nums) - 1)


# ---------- Task 11 ----------
def mergeSort(nums):
    if len(nums) <= 1:
        return nums
    
    mid = len(nums) // 2
    left = mergeSort(nums[:mid])
    right = mergeSort(nums[mid:])
    
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    
    return result


# ---------- Task 12 ----------
def heapSort(nums):
    def heapify(n, i):
        largest = i
        left = 2*i + 1
        right = 2*i + 2
        
        if left < n and nums[left] > nums[largest]:
            largest = left
        
        if right < n and nums[right] > nums[largest]:
            largest = right
        
        if largest != i:
            nums[i], nums[largest] = nums[largest], nums[i]
            heapify(n, largest)
    
    n = len(nums)
    
    for i in range(n//2 - 1, -1, -1):
        heapify(n, i)
    
    for i in range(n-1, 0, -1):
        nums[i], nums[0] = nums[0], nums[i]
        heapify(i, 0)
