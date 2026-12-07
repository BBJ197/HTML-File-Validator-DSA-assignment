from stack import Stack

with open("index.html", "r", encoding="utf-8") as file:
    html = file.read()

opning_sack = Stack()


for line in html.splitlines():
    index = 0
    while index < len(line) - 1:
        opning = line[index:].find("<")
        if opning == -1:
            break
        elif line[index + opning + 1] == "/":
            closing = line[index + opning + 1:].find(">")
            closing_tag = (line[index + opning + 2: index + opning + 1 + closing])
            if closing_tag == opning_sack.peek():
                opning_sack.pop()
            index += opning + closing + 2
        else:
            closing = line[index + opning + 1:].find(">")
            space = line[index + opning + 1:].find(" ")
            if space != -1:
                opning_sack.push(line[index + opning + 1: index + opning + 1 + space])
                index += opning + closing + 2
            else:
                opning_sack.push(line[index + opning + 1: index + opning + 1 + closing])
                index += opning + closing + 2

print("Opening tags:", opning_sack.array)
