# You are given a node that is the beginning of a linked list. This list contains a dangling piece and a loop. Your objective is to determine the length of the loop.

# For example in the following picture the size of the dangling piece is 3 and the loop size is 12:



# # Use the `next' attribute to get the following node
# node.next
# Notes:

# do NOT mutate the nodes!
# in some cases there can be just a loop, with no dangling piece.
# Don't miss dmitry's article in the discussion after you pass the Kata !!

def loop_size(node):
    slow = node
    fast = node

    while True:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            break

    count = 1
    current = slow.next
    while current != slow:
        current = current.next
        count += 1

    return count