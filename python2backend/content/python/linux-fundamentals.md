# Linux fundamentals

## Concept
Linux is the operating system that runs most servers. A few core commands cover most daily work.

## Real-world analogy
Learning the controls of a truck before driving it on a long road: servers are where your backend will live.

## Why it matters
Your deployed backend will almost certainly run on Linux.

## Code demonstration
    ls -l                  # list files with permissions
    chmod +x script.sh     # make a file executable
    cat app.log            # show a file
    grep "ERROR" app.log   # search inside a file
    ps aux                 # list running processes
    sudo apt update        # run a command as administrator

## Step-by-step
1. `ls -l` shows who can read, write or run each file.
2. `chmod` changes those permissions.
3. `grep` finds lines containing a word.
4. `sudo` runs a command with administrator rights, so use it carefully.

## Challenge
Create a text file with 5 lines, then use `grep` to show only the lines containing a chosen word.

## Further reading
https://ubuntu.com/tutorials/command-line-for-beginners