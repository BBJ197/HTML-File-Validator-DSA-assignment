from stack import Stack

with open("index.html", "r", encoding="utf-8") as file:
    html = file.read()


void_tags = [
    "area", "base", "br", "col", "embed",
    "hr", "img", "input", "link", "meta",
    "param", "source", "track", "wbr", "!DOCTYPE"
]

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
                opning_tag = line[index + opning + 1: index + opning + 1 + space]
                if opning_tag not in void_tags:
                    opning_sack.push(opning_tag)
                index += opning + closing + 2
            else:
                opning_tag = line[index + opning + 1: index + opning + 1 + closing]
                if opning_tag not in void_tags:
                    opning_sack.push(opning_tag)
                index += opning + closing + 2

if opning_sack.array == []:
    print("valid html file")
else:
    print("invalid html file")
