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

strs = ["eat","tea","tan","ate","nat","bat"]
strs2 = [""]

def group_anagrams1(strs):
  groups = {}

  for word in strs:
    count = Counter(word)

    key = tuple(count[chr(ord('a')+i)] for i in range(26))

    if key not in groups:
      groups[key] = []
    
    groups[key].append(word)
  
  return list(groups.values())



# Time complexity - O(n * k) - k is how many letters in a word
print(group_anagrams1(strs))