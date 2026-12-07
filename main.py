from stack import Stack
import sys


void_tags = [
    "area", "base", "br", "col", "embed",
    "hr", "img", "input", "link", "meta",
    "param", "source", "track", "wbr", "!doctype"
]

opning_sack = Stack()

tags = []
number = 0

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

if not html.lower().startswith("<!doctype html>"):
    print("Error: The file does not start with <!DOCTYPE html>")
    sys.exit(1)

def find_closing(data):
    quote = None

    for i in range(len(data)):
        if quote is not None:
            if data[i] == quote:
                quote = None

        elif data[i] == '"' or data[i] == "'":
            quote = data[i]

        elif data[i] == ">":
            return i

    return -1

def validate_structure(opning_tag, number):
    if opning_sack.is_empty():
        parent = None
    else:
        parent = opning_sack.peek()[0]

    if opning_tag == "!doctype":
        return

    if opning_tag == "html":
        if parent is not None or "html" in tags:
            print(f"Line {number}: Invalid html root")
            sys.exit(1)

    elif opning_tag == "head":
        if parent != "html" or "head" in tags:
            print(f"Line {number}: Invalid head tag")
            sys.exit(1)

    elif opning_tag == "body":
        if parent != "html" or "body" in tags:
            print(f"Line {number}: Invalid body tag")
            sys.exit(1)

        if "head" not in tags:
            print(f"Line {number}: head must come before body")
            sys.exit(1)

    else:
        if parent is None or parent == "html":
            print(f"Line {number}: Invalid position of {opning_tag}")
            sys.exit(1)

for line in html.splitlines():
    index = 0
    number += 1
    while index < len(line) - 1:
        opning = line[index:].find("<")
        cotation = line[index:].find('"')

        if opning == -1:
            break
        
        if line[index + opning:].startswith("<!--"):
            comment = line[index + opning + 1:].find("-->")
            if comment == -1:
                print(f"Line {number}: unfinished comment")
                sys.exit(1)
            index += opning + comment + 4
            
        elif line[index + opning + 1] == "/":
            closing = find_closing(line[index + opning + 1:])
            if closing == -1:
                print(f"Line {number}: unfinished tag")
                sys.exit(1)
            closing_tag = (line[index + opning + 2: index + opning + 1 + closing]).lower()
            if closing_tag == "":
                print(f"Line {number}: empty closing tag")
                sys.exit(1)
            if closing_tag == opning_sack.peek()[0]:
                opning_sack.pop()
            else:
                print(f"Line {opning_sack.peek()[1]}: {opning_sack.peek()[0]} tag is not closed properly")
                exit()
            index += opning + closing + 2
        else:
            closing = find_closing(line[index + opning + 1:])
            if closing == -1:
                add = 1
                while line[index + opning + add:].find("<") != -1:
                    add += 1
                    if line[index + opning + add:].find(">") != -1:
                        closing = line[index + opning + add:].find(">")
                        break
                print(f"Line {number}: unfinished tag")
                sys.exit(1)
            space = line[index + opning + 1:index + opning + 1 + closing].find(" ")
            if space != -1:
                opning_tag = line[index + opning + 1: index + opning + 1 + space].lower()
                if opning_tag == "":
                    print(f"Line {number}: empty opening tag")
                    sys.exit(1)
                if opning_tag.endswith("/"):
                    opning_tag = opning_tag[:-1]

                validate_structure(opning_tag, number)

                if opning_tag not in void_tags:
                    opning_sack.push((opning_tag, number))
                    tags.append(opning_tag)
                index += opning + closing + 2
            else:
                opning_tag = line[index + opning + 1: index + opning + 1 + closing].lower()
                if opning_tag == "":
                    print(f"Line {number}: empty opening tag")
                    sys.exit(1)
                if opning_tag.endswith("/"):
                    opning_tag = opning_tag[:-1]
                
                validate_structure(opning_tag, number)

                if opning_tag not in void_tags:
                    opning_sack.push((opning_tag, number))
                    tags.append(opning_tag)
                index += opning + closing + 2
if not opning_sack.is_empty():
    print(f"Line {opning_sack.peek()[1]}: {opning_sack.peek()[0]} tag is not closed properly")
    sys.exit(1)

required_tags = ["html", "head", "body"]

for tag in required_tags:
    if tag not in tags:
        print(f"Line {number}: Missing {tag} tag")
        sys.exit(1)

print("Valid HTML under the assignment rules")