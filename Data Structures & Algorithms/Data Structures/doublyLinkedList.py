from collections.abc import Iterator
from typing import Any

class Node:
    def __init__(self, data: Any) -> None:
        """
        Initializes the Node required for making an object of DoublyLinkedList.
        """
        self.data: Any = data
        self.next: Node | None = None 
        self.prev: Node | None = None

class DoublyLinkedList:
    def __init__(self) -> None:
        """
        Initializes the required things for a new object of DoublyLinkedList.
        """
        self.head: Node | None = None 
        self.tail: Node | None = None

    def __iter__(self) -> Iterator:
        """
        Allows loops to be used on the objects from DoublyLinkedList data type. For example: for item in doublyLinkedList1, 'item' in this would be node.data instead of the Node object.
        """
        cur: Node | None = self.head

        while cur is not None:
            yield cur.data
            cur = cur.next

    def __str__(self) -> str:
        """
        Returns a string holding all the data of each nodes in the linked list. For example: str(doublyLinkedList1), this could result in 'Type: DoublyLinkedList, Values: 2, 3, 1' if the doublyLinkedList1 is holding values 2, 3, 1 in the exact order.
        """
        values: list[str] = []
        for i in self:
            values.append(str(i))
        return f"Type: DoublyLinkedList, Values: {", ".join(values)}"

    def __eq__(self, other: object) -> bool:
        """
        Returns a boolean by comparing all the elements from one DoublyLinkedList object to another. For example: if doublyLinkedList1 == doublyLinkedList2, this comparison would check if all the values in the list are the same from left to right.
        """
        if not isinstance(other, DoublyLinkedList):
            return NotImplemented

        return list(self) == list(other)

    def __contains__(self, item:Any) -> bool:
        """
        Returns a boolean by checking if a given item exists in the linked list or not. For example: if 3 in doublyLinkedList1, this is checking if the linked list 'doublyLinkedList1' has a node with the value of 3.
        """
        return self.has(item)

    def __bool__(self) -> bool:
        """
        Returns a boolean value depending on whether the DoublyLinkedList object is empty or not. For example, if doublyLinkedList1, this returns True if the 'doublyLinkedList1' has at least 1 node, or it returns False if the linked list is empty.
        """
        return self.head is not None

    def __len__(self) -> int:
        """
        Returns the length of an object of DoublyLinkedList type. For example, len(doublyLinkedList1), this would return the amount of nodes the linked list holds.
        """
        return sum(1 for _ in self)

    def __and__(self, other: DoublyLinkedList) -> DoublyLinkedList:
        """
        Returns a new DoublyLinkedList containing only the values present in both lists. For example, print(doublyLinkedList1 & doublyLinkedList2), returns a new DoublyLinkedList containing the values that are found in both doublyLinkedList1 and doublyLinkedList2.
        """
        if not isinstance(other, DoublyLinkedList):
            return NotImplemented

        doublyLinkedList = DoublyLinkedList()
        other_counts = {}
        
        for item in other:
            other_counts[item] = other_counts.get(item, 0) + 1

        for selfData in self:
            if other_counts.get(selfData, 0) > 0:
                doublyLinkedList.append(selfData)
                other_counts[selfData] -= 1

        return doublyLinkedList

    def __or__(self, other: DoublyLinkedList) -> DoublyLinkedList:
        """
        Returns a new DoublyLinkedList containing all combined values from both lists. For example, print(doublyLinkedList1 | doublyLinkedList2), returns a new DoublyLinkedList containing every value found in either list1 or list2.
        """
        if not isinstance(other, DoublyLinkedList):
            return NotImplemented

        doublyLinkedList = DoublyLinkedList()
        self_counts = {}

        for selfData in self:
            doublyLinkedList.append(selfData)
            self_counts[selfData] = self_counts.get(selfData, 0) + 1

        for otherData in other:
            if self_counts.get(otherData, 0) > 0:
                self_counts[otherData] -= 1
            else:
                doublyLinkedList.append(otherData)

        return doublyLinkedList

    def __xor__(self, other: DoublyLinkedList) -> DoublyLinkedList:
        """
        Returns a new DoublyLinkedList containing only the values present in one list or the other, but not both. For example, print(doublyLinkedList1 ^ doublyLinkedList2) returns a new DoublyLinkedList containing every value unique to either list1 or list2.
        """
        if not isinstance(other, DoublyLinkedList):
            return NotImplemented
        
        doublyLinkedList = DoublyLinkedList()
        self_counts = {}
        other_counts = {}

        for item in self:
            self_counts[item] = self_counts.get(item, 0) + 1

        for item in other:
            other_counts[item] = other_counts.get(item, 0) + 1

        for item in self:
            if other_counts.get(item, 0) > 0:
                other_counts[item] -= 1
            else:
                doublyLinkedList.append(item)

        for item in other:
            if self_counts.get(item, 0) > 0:
                self_counts[item] -= 1
            else:
                doublyLinkedList.append(item)

        return doublyLinkedList

    def insert(self, idx: int, data: Any) -> DoublyLinkedList:
        """
        Returns the same object, but inserts the given value in the linked list at a specific index. For example, doublyLinkedList1.insert(2, 10), this would make a new node holding the value of 10 and then insert it at the index of 2 in the doublyLinkedList1, and at the end returns the list.
        """
        if idx < 0:
            raise IndexError("Index cannot be negative")

        newNode: Node = Node(data)

        if self.head is None:
            if idx != 0:
                raise IndexError("Index out of bounds")
            self.head = newNode
            self.tail = newNode
            return self

        if idx == 0:
            newNode.next = self.head
            self.head.prev = newNode
            self.head = newNode
            return self

        cur: Node | None = self.head
        for _ in range(idx):
            if cur is None:
                raise IndexError("Index out of bounds")
            cur = cur.next

        if cur is None:
            if self.tail is not None:
                self.tail.next = newNode
                newNode.prev = self.tail
            self.tail = newNode
            return self

        previous: Node | None = cur.prev
        if previous is not None:
            previous.next = newNode
        newNode.prev = previous
        newNode.next = cur
        cur.prev = newNode

        return self

    def append(self, data: Any) -> DoublyLinkedList:
        """
        Returns the same object, but appends the given value at the very end of the list. For example, doublyLinkedList1.append(10), this would add a node holding the value of 10 to the end of the list, and then returns the list.
        """
        newNode: Node = Node(data)
        if self.head is None:
            self.head = newNode
            self.tail = newNode
            return self

        if self.tail is not None:
            self.tail.next = newNode
            newNode.prev = self.tail
            self.tail = newNode

        return self

    def prepend(self, data: Any) -> DoublyLinkedList:
        """
        Returns the same object, but prepends the given value at the very start of the list. For example, doublyLinkedList1.prepend(10), this would add a node holding the value of 10 to the start of the list, and then returns the list.
        """
        newNode = Node(data)
        if self.head is None:
            self.head = newNode
            self.tail = newNode
            return self

        self.head.prev = newNode
        newNode.next = self.head
        self.head = newNode

        return self

    def pop(self, idx: int | None = None) -> Any:
        """
        Removes the last element from the linked list if index is not provided and returns its value, or None if the list is empty. For example, doublyLinkedList1.pop(), this would remove the very last element in the list as the index is not specified and return the value that was removed.
        """
        if self.head is None:
            return None

        if idx is not None and idx < 0:
            raise IndexError("Index cannot be negative")

        if idx is None:
            cur: Node = self.tail  # type: ignore
        else:
            cur = self.head
            for _ in range(idx):
                if cur.next is None:
                    raise IndexError("Index out of bounds")
                cur = cur.next

        if cur.prev is not None:
            cur.prev.next = cur.next
        else:
            self.head = cur.next

        if cur.next is not None:
            cur.next.prev = cur.prev
        else:
            self.tail = cur.prev

        return cur.data

    def popFirst(self) -> Any:
        """
        Removes the first element from the linked list and returns its value, or None if the list is empty. For example, doublyLinkedList1.popFirst(), this would remove the very first element in the list and return the value that was removed.
        """
        if self.head is None:
            return None

        data: Any = self.head.data
        self.head = self.head.next

        if self.head is not None:
            self.head.prev = None
        else:
            self.tail = None

        return data

    def remove(self, data: Any) -> DoublyLinkedList:
        """
        Returns the same object, but removes the first given value from the doubly linked list. For example, doublyLinkedList1.remove(10), this would get rid of the first 10 that exists in the list, and then returns the list.
        """
        cur: Node | None = self.head

        while cur is not None:
            if cur.data == data:
                if cur.prev is None:
                    self.head = cur.next
                else:
                    cur.prev.next = cur.next

                if cur.next is None:
                    self.tail = cur.prev
                else:
                    cur.next.prev = cur.prev

                return self
            cur = cur.next

        return self

    def length(self) -> int:
        """
        Returns an integer representing the amount of elements in the linked list. For example, doublyLinkedList1.length(), this would return a number that describes the amount of elements there are in the list.
        """
        return len(self)

    def count(self, data: Any) -> int:
        """
        Returns an integer representing the amount of times a given value exists in the linked list. For example, doublyLinkedList1.count(10), this would return a number that describes how many times the value 10 exists in the list.
        """
        return sum(1 for item in self if item == data)

    def has(self, data: Any) -> bool:
        """
        Returns a boolean by checking if a given value exists in the linked list or not. For example, doublyLinkedList1.has(10), this would return True if the value 10 exists in the list, or it would return False if the value 10 does not exist in the list.
        """
        cur: Node | None = self.head

        while cur is not None:
            if cur.data == data:
                return True
            cur = cur.next
        return False

    def printList(self) -> None:
        if self.head is None:
            print("Doubly Linked List is Empty")
            return
        elements:list[str] = []
        cur: Node | None = self.head

        while cur is not None:
            elements.append(str(cur.data))
            cur = cur.next

        print("None <-> " + " <-> ".join(elements) + " <-> None")

    def reverse(self) -> None:
        pass
if __name__ == "__main__":
    linList = DoublyLinkedList()
    linList.append(1)
    linList.append(2)
    linList.append(3)
    linList.append(4)
    linList.append(5)
    linList.remove(3)
    linList.printList()