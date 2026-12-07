from stack import Stack

with open("index.html", "r", encoding="utf-8") as file:
    html = file.read()

opning_sack = Stack()
closing_tags = []
for line in html.splitlines():
    index = 0
    while index < len(line) - 1:
        opning = line[index:].find("<")
        if line[index + opning + 1] == "/":
            closing = line[index + opning + 1:].find(">")
            closing_tags.append(line[index + opning + 2: index + opning + 1 + closing])
            index += opning + closing + 2
        else:
            closing = line[index + opning + 1:].find(">")
            opning_sack.push(line[index + opning + 1: index + opning + 1 + closing])
            index += opning + closing + 2

print("Opening tags:", opning_sack.array)
print("Closing tags:", closing_tags)