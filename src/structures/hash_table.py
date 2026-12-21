"""A small separate-chaining hash table for learning purposes."""
from typing import Generic, TypeVar
K=TypeVar("K"); V=TypeVar("V")
class HashTable(Generic[K,V]):
    """Dictionary-like table; Python's dict is preferable in applications."""
    def __init__(self,capacity:int=8):
        if capacity<=0: raise ValueError("capacity must be positive")
        self._buckets:list[list[tuple[K,V]]]=[[] for _ in range(capacity)]; self._size=0
    def _bucket(self,key:K)->list[tuple[K,V]]: return self._buckets[hash(key)%len(self._buckets)]
    def set(self,key:K,value:V)->None:
        bucket=self._bucket(key)
        for i,(old,_) in enumerate(bucket):
            if old==key: bucket[i]=(key,value); return
        bucket.append((key,value)); self._size+=1
    def get(self,key:K,default=None):
        for old,value in self._bucket(key):
            if old==key: return value
        return default
    def __len__(self)->int: return self._size
