from stack import Stack
import sys


void_tags = [
    "area", "base", "br", "col", "embed",
    "hr", "img", "input", "link", "meta",
    "param", "source", "track", "wbr"
]

opning_sack = Stack()


if len(sys.argv) != 2:
    print("provide 1 python and 1 html file path")
    sys.exit(1)

file_path = sys.argv[1]

if file_path.lower().endswith(".html") == False:
    print("Error: The file is not an HTML file")
    sys.exit(1)

try:
    with open(file_path, "r", encoding="utf-8") as file:
        html = file.read()

except OSError:
    print("Error: Cannot open or read the file")
    sys.exit(1)

except UnicodeDecodeError:
    print("Error: The file is not valid UTF-8")
    sys.exit(1)

for line in html.splitlines():
    index = 0
    while index < len(line) - 1:
        opning = line[index:].find("<")
        if opning == -1:
            break
        if line[index + opning + 1] == "!":
            break
        elif line[index + opning + 1] == "/":
            closing = line[index + opning + 1:].find(">")
            closing_tag = (line[index + opning + 2: index + opning + 1 + closing])
            if closing_tag == opning_sack.peek():
                opning_sack.pop()
            else:
                print("invalid html file")
                exit()
            index += opning + closing + 2
        else:
            closing = line[index + opning + 1:].find(">")
            space = line[index + opning + 1:index + opning + 1 + closing].find(" ")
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
