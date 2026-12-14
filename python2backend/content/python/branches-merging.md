# Branches and merging

## Concept
A branch is a separate line of work. Merging brings it back into the main line.

## Real-world analogy
Writing a draft on a photocopy, then copying the approved changes onto the original.

## Why it matters
You can build a feature without risking the working version of your project.

## Code demonstration
    git switch -c feature/login
    git add .
    git commit -m "feat: add login"
    git switch main
    git merge feature/login
    git branch -d feature/login

## Step-by-step
1. `git switch -c` creates a branch and moves to it.
2. Commits on the branch do not touch `main`.
3. `git merge` brings the branch's commits into the current branch.
4. If both branches changed the same line, Git asks you to resolve a conflict.

## Challenge
Create a branch, change a file, merge it, then create a deliberate conflict and resolve it.

## Further reading
https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell