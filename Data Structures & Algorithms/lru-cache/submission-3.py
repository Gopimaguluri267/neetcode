class ListNode:
    def __init__(self, key, val, next=None, prev=None):
        self.key = key
        self.val = val
        self.next = next
        self.prev = prev

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.counter = 0
        self.cache = {}
        self.head = ListNode(None, None)
        self.tail = ListNode(None, None)
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key][-1]
            
            node_prev = node.prev
            node_nxt = node.next
            node_prev.next = node_nxt
            node_nxt.prev = node_prev

            prev = self.tail.prev
            self.tail.prev = node
            prev.next = node
            node.next = self.tail
            node.prev = prev
            return node.val
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key not in self.cache:
            if self.counter >= self.capacity:
                nxt = self.head.next
                self.head.next = nxt.next
                nxt.next.prev = self.head
                del self.cache[nxt.key]
                self.counter -= 1

            node = ListNode(key, value)
            self.cache[key] = [value, node]
            self.counter += 1
        else:
            node = self.cache[key][-1]
            node.val = value
            self.cache[key] = [value, node]
            
            node_prev = node.prev
            node_nxt = node.next
            node_prev.next = node_nxt
            node_nxt.prev = node_prev

        prev = self.tail.prev
        self.tail.prev = node
        prev.next = node
        node.next = self.tail
        node.prev = prev
