from stack import Stack

test = Stack()

assert test.is_empty() == True

test.push("a")
test.push("b")

assert test.peek() == "b"
assert test.len() == 2

test.pop()
assert test.peek() == "a"
assert test.len() == 1

print("all tests hv passed successfully")