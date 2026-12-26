'''
input:["eat", "tea", "tan", "ate", "nat", "bat"]
output:[["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]

review default dict: https://www.geeksforgeeks.org/python/defaultdict-in-python/
'''

from collections import defaultdict
from collections import Counter

#way1
def group_anagrams(strs):
  groups = defaultdict(list)
  for s in strs:
    groups[''.join(sorted(s))].append(s)
  return list(groups.values())

# print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))

def group_anagrams2(strs):
  result = defaultdict(list)
   
  for char in strs:
    key = ''.join(sorted(char))
    
    result[key].append(char)

  return list(result.values())



strs = ["eat","tea","tan","ate","nat","bat"]
strs2 = ["a"]
strs3 = [""]

# print(group_anagrams2(strs))
# print(group_anagrams2(strs2))
# print(group_anagrams2(strs3))

# Time: O(n * k log k)
# Space: O(n * k)

# Time complexity - O(n * k) - k is how many letters in a word


def group_anagrams1(strs):
  group = {}
  for word in strs:
    count = Counter(word)
  
    key = tuple(count[chr(ord('a')+i)] for i in range(26))
    
    if key not in group:
       group[key] = []
    
    group[key].append(word)
  
  return list(group.values())

print(group_anagrams1(strs))
print(group_anagrams1(strs2))
