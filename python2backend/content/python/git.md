# Git fundamentals

## Concept
Git is a version control system that tracks changes to your code over time.

## Real-world analogy
A time machine with labelled checkpoints: you can always return to a working version.

## Why it matters
Every professional project uses Git. It lets you experiment safely and collaborate.

## Code demonstration
    git init                      # start tracking a folder
    git add .                     # stage all changes
    git commit -m "first commit"  # save a checkpoint
    git log --oneline             # see history
    git diff                      # see uncommitted changes

## Step-by-step
1. `git init` creates a hidden `.git` folder in your project.
2. `git add` tells Git which changes to include in the next commit.
3. `git commit -m "message"` saves a snapshot with a description.
4. `git log` shows your history. `--oneline` keeps it compact.
5. `git diff` shows what you changed but haven't staged yet.

## Challenge
Create a new folder, initialise Git, add a file and make three commits with different messages. Use `git log --oneline` to verify.

## Further reading
https://git-scm.com/docs/gittutorial