# File handling

## Concept
Your program can read from and write to files on disk.

## Real-world analogy
A notebook: you can read what is written, add new notes or start a fresh page.

## Why it matters
Variables disappear when a program ends. Files keep data.

## Code demonstration
    with open("notes.txt", "w") as f:
        f.write("Learn Python\n")

    with open("notes.txt") as f:
        for line in f:
            print(line.strip())

## Step-by-step
1. `"w"` writes (and erases), `"a"` appends, `"r"` reads.
2. `with` closes the file automatically, even after an error.
3. Looping over the file gives one line at a time.

## Challenge
Save three names to a file, then read them back and print them in capitals.

## Further reading
https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files
