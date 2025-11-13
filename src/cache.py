"""
In-memory cache with pluggable eviction using the Strategy pattern.
Supports LRU and FIFO with O(1) get/put on average.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Optional, Protocol

# -------------------------
# Doubly Linked List (DLL)
# -------------------------

@dataclass
class _Node:
    key: Any
    prev: Optional["_Node"] = None
    next: Optional["_Node"] = None


class _DoublyLinkedList:
    def __init__(self) -> None:
        self.head: Optional[_Node] = None
        self.tail: Optional[_Node] = None

    def push_front(self, node: _Node) -> None:
        node.prev = None
        node.next = self.head
        if self.head:
            self.head.prev = node
        self.head = node
        if self.tail is None:
            self.tail = node

    def push_back(self, node: _Node) -> None:
        node.next = None
        node.prev = self.tail
        if self.tail:
            self.tail.next = node
        self.tail = node
        if self.head is None:
            self.head = node

    def pop_front(self) -> Optional[_Node]:
        if self.head is None:
            return None
        node = self.head
        self.remove(node)
        return node

    def pop_back(self) -> Optional[_Node]:
        if self.tail is None:
            return None
        node = self.tail
        self.remove(node)
        return node

    def remove(self, node: _Node) -> None:
        if node.prev:
            node.prev.next = node.next
        else:
            self.head = node.next
        if node.next:
            node.next.prev = node.prev
        else:
            self.tail = node.prev
        node.prev = node.next = None

    def move_to_front(self, node: _Node) -> None:
        if node is self.head:
            return
        self.remove(node)
        self.push_front(node)


# -------------------------
# Eviction Policies
# -------------------------

class EvictionPolicy(Protocol):
    def on_get(self, key: Any) -> None: ...
    def on_put_new(self, key: Any) -> None: ...
    def on_put_update(self, key: Any) -> None: ...
    def evict_key(self) -> Optional[Any]: ...


class LRUEvictionPolicy(EvictionPolicy):
    """Least Recently Used — move accessed item to front; evict from tail."""
    def __init__(self) -> None:
        self.dll = _DoublyLinkedList()
        self.nodes: Dict[Any, _Node] = {}

    def on_get(self, key: Any) -> None:
        node = self.nodes.get(key)
        if node:
            self.dll.move_to_front(node)

    def on_put_new(self, key: Any) -> None:
        node = _Node(key)
        self.nodes[key] = node
        self.dll.push_front(node)

    def on_put_update(self, key: Any) -> None:
        node = self.nodes.get(key)
        if node:
            self.dll.move_to_front(node)

    def evict_key(self) -> Optional[Any]:
        node = self.dll.pop_back()
        if not node:
            return None
        self.nodes.pop(node.key, None)
        return node.key


class FIFOEvictionPolicy(EvictionPolicy):
    """First-In First-Out — preserve insertion order; evict oldest (front)."""
    def __init__(self) -> None:
        self.dll = _DoublyLinkedList()
        self.nodes: Dict[Any, _Node] = {}

    def on_get(self, key: Any) -> None:
        pass  # reads do not affect order

    def on_put_new(self, key: Any) -> None:
        node = _Node(key)
        self.nodes[key] = node
        self.dll.push_back(node)

    def on_put_update(self, key: Any) -> None:
        pass  # updates do not change order

    def evict_key(self) -> Optional[Any]:
        node = self.dll.pop_front()
        if not node:
            return None
        self.nodes.pop(node.key, None)
        return node.key


# -------------------------
# Cache Implementation
# -------------------------

class Cache:
    def __init__(self, capacity: int, policy: EvictionPolicy) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._capacity = capacity
        self._policy = policy
        self._store: Dict[Any, Any] = {}

    def get(self, key: Any) -> Optional[Any]:
        val = self._store.get(key)
        if val is not None:
            self._policy.on_get(key)
        return val

    def put(self, key: Any, value: Any) -> None:
        if key in self._store:
            self._store[key] = value
            self._policy.on_put_update(key)
        else:
            self._store[key] = value
            self._policy.on_put_new(key)
            if len(self._store) > self._capacity:
                victim = self._policy.evict_key()
                if victim and victim in self._store:
                    del self._store[victim]

    def __len__(self) -> int:
        return len(self._store)

    def __contains__(self, key: Any) -> bool:
        return key in self._store

    def __repr__(self) -> str:
        return f"Cache(capacity={self._capacity}, size={len(self)}, policy={self._policy.__class__.__name__})"

