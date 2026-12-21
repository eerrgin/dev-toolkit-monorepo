"""Prefix tree for efficient word and prefix lookup."""
class Trie:
    """Store lowercase-normalized strings as character paths."""
    _END="\0"
    def __init__(self): self._root={}
    def insert(self,word:str)->None:
        node=self._root
        for char in word.casefold(): node=node.setdefault(char,{})
        node[self._END]=True
    def contains(self,word:str)->bool:
        node=self._root
        for char in word.casefold():
            if char not in node: return False
            node=node[char]
        return self._END in node
    def has_prefix(self,prefix:str)->bool:
        node=self._root
        for char in prefix.casefold():
            if char not in node: return False
            node=node[char]
        return True
