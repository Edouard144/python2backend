# Pull requests

## Concept
A pull request proposes changes from your branch so others can review them before merging.

## Real-world analogy
Handing in an essay draft to a teacher for comments before it is final.

## Why it matters
Pull requests are how teams and open-source projects accept contributions safely.

## Code demonstration
    git switch -c fix/typo
    git commit -am "docs: fix typo in README"
    git push -u origin fix/typo
    # then open the pull request on GitHub

## Step-by-step
1. Work on a branch, never directly on `main`.
2. Push the branch to GitHub.
3. Open a pull request with a clear title and description.
4. Reviewers comment, you update, then it is merged.

## Challenge
Fork a small open-source repository, fix one typo and open a pull request.

## Further reading
https://docs.github.com/en/pull-requests