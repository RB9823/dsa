'''class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False

class PrefixTree:
    def __init__(self):
        self.root = TrieNode()
        
    def insert(self, word: str) -> None:
        current_node = self.root
        for char in word:
            if char not in current_node.children:
                current_node.children[char] = TrieNode() # init a new node, insert into the map
            current_node = current_node.children[char] # move over to the next node, in child of the current char
        current_node.end = True

    def search(self, word: str) -> bool:
        current_node = self.root
        for char in word:
            if char not in current_node.children:
                return False
            current_node = current_node.children[char]
        return current_node.end
        
    def startsWith(self, prefix: str) -> bool:
        current_node = self.root
        for char in prefix:
            if char not in current_node.children:
                return False
            current_node = current_node.children[char]
        return True'''

class TrieNode:
    def __init__(self):
        self.children = [None] * 26 # might be longer, depends on the input space; here it is a-z lower case
        self.end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()
        
    def insert(self, word: str) -> None:
        current_node = self.root
        for char in word:
            pos = ord(char) - ord('a')
            if not current_node.children[pos]:
                current_node.children[pos] = TrieNode() # init a new node, insert into the arr
            current_node = current_node.children[pos] # move over to the next node, in child of the current char
        current_node.end = True

    def search(self, word: str) -> bool:
        current_node = self.root
        for char in word:
            pos = ord(char) - ord('a')
            if not current_node.children[pos]:
                return False
            current_node = current_node.children[pos]
        return current_node.end
        
    def startsWith(self, prefix: str) -> bool:
        current_node = self.root
        for char in prefix:
            pos = ord(char) - ord('a')
            if not current_node.children[pos]:
                return False
            current_node = current_node.children[pos]
        return True