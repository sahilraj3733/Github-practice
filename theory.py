print("Hello world")
# Github Notes
"""
step 1: git init   for to initialize the git repository
step 2: git add .  for to add all the files to the staging area
step 3: git commit -m "first commit"
step 4: git branch -M main                                  for to rename the branch name to main
step 5: git remote add origin <your-repository-url>         for to add the remote repository URL
step 6: git push -u origin main     main is branch name                        for to push the changes to the remote repository
        if you want to push on some other branch then write that brach name


- you can create a new brach by any point of commit
    - git log --oneline    to see the commit history in a concise format
    - git checkout <commit-hash>   for to switch to a specific commit
    - git switch -c branch-name → Create a branch at the current commit. and switch to that
    - git branch <branch-name> -> to create a new branch
    - git branch <branch-name> shaw -> to create new branch on any commit
    - git checkout main   or switch    for to switch to the main branch
    - git pull origin main    for to pull the latest changes from the remote repository

- Branch merging
    - merging happens at checked out branch.(means current branch)
    - git merge new-branch    always do this by main branch
    - then git add .
            git commit -m""


git commands:
    git diff → Show changes between commits, commit and working tree, etc.
    git diff --staged → Show changes between staged changes and the last commit.
    git tag -a <tagname> → Create a new tag.
    git tag -d <tagname> → Delete a tag.
    git branch <branch-name> sha  -> create branch on particular commit
    git log --oneline --all
    git log --oneline --all --graph   -> to plot all 

    git branch -d <branch name>  to delete branch
"""
