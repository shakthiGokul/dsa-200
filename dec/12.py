class LinkedList:
    def __init__(self, value):
        self.value = value
        self.next = None


def removeKthNodeFromEnd(head, k):
    fistNode = head
    secondNode = head

    counter = 1

    while counter <= k:
        secondNode = secondNode.next
        counter += 1
    if secondNode is None:
        head.value = head.next.value
        head.next = head.next.next
        return
    fistNode = head
    while secondNode.next is not None:
        fistNode = fistNode.next
        secondNode = secondNode.next
    fistNode.next = fistNode.next.next
