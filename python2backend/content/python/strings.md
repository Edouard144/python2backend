# Strings and string operations

## Concept
A string is text. Python gives you many tools to work with it.

## Real-world analogy
A string is a row of letters on a shelf. You can read any position, cut a piece or replace a word.

## Why it matters
Names, emails and messages are all strings.

## Code demonstration
    word = "Backend"
    print(word.upper(), len(word))
    print(word[0], word[-1], word[0:4])
    print("end" in word.lower())
    print(f"I love {word}")

## Step-by-step
1. `len()` counts characters.
2. `word[0]` is the first character, `word[-1]` the last.
3. `word[0:4]` is a slice: positions 0 to 3.
4. An f-string puts variables inside text.

## Challenge
Ask for a full name and print the initials in capital letters.

## Further reading
https://docs.python.org/3/library/stdtypes.html#string-methods
