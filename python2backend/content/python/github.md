# GitHub collaboration

## Concept
GitHub is a platform for hosting Git repositories and collaborating with others.

## Real-world analogy
A shared workspace where teams review, discuss and merge each other's work.

## Why it matters
Almost every professional project uses GitHub (or similar) for collaboration.

## Code demonstration
    # On GitHub web interface:
    # 1. Create a new repository
    # 2. Clone it locally:
    git clone https://github.com/user/repo.git

    # 3. Create a branch, commit, push
    git switch -c feature/new-thing
    git add .
    git commit -m "feat: add new thing"
    git push -u origin feature/new-thing

    # 4. Open a Pull Request on GitHub

## Step-by-step
1. Create a GitHub account and a new repository.
2. Clone the repository to your computer.
3. Make changes on a branch, push the branch.
4. Open a Pull Request for review.
5. After approval, merge the PR.

## Challenge
Create a GitHub repository, push a small Python project, and open a PR against your own repo.

## Further reading
https://docs.github.com/en/get-started