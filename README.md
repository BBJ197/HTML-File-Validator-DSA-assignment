# Music Playlist Engine##

I hv used stack to validate order f each tags

## Features

- accepts html file path to test it
- make sure the path is valid and readable
- makes sure it has <!DOCTYPE html>
- meke sure it doesent affected by tags inside " and comments
- odentify comments and make sure they r closed
- when i find opning tags that r not void it adds it to stack
- and when it find closing tag it checks wheter its opning tag is at the top of the tag and pops it
- filters void tags
- make sure head is above body

## How to Run

### to run valid html file

```bash
python main.py valid.html
```

### to run invalid html file

```bash
python main.py invalid.html
```

## Testing

```bash
python stack_test.py
```
