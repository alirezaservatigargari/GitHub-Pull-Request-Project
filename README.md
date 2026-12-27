# GitHub Pull Request Demo

This repository is prepared for the Pull Request assignment.

## Branches and commits

- `main`: starting version of `project.txt`.
- `pr-update`: contains two commits, ready to be pushed and submitted as one Pull Request.
  1. Adds the required Pull Request sentence.
  2. Adds a short follow-up note to demonstrate that the open Pull Request updates automatically.

## Publish this repository

Create a **public** empty repository on GitHub named `GitHub-Pull-Request-Project`.
Do not initialize it with a README, license, or .gitignore.

Then run these commands from this folder:

```bash
git remote add origin https://github.com/YOUR-USERNAME/GitHub-Pull-Request-Project.git
git push -u origin main
git push -u origin pr-update
```

Replace `YOUR-USERNAME` with your GitHub username.

## Create and complete the Pull Request

1. On GitHub, open a Pull Request from `pr-update` into `main`.
2. Suggested title: `Add project notes through a Pull Request`
3. Suggested description:
   `This PR adds the requested Pull Request note and a follow-up clarification.
   The changes are isolated on pr-update and are ready for review.`
4. Confirm the PR shows both commits.
5. Choose **Squash and merge** and use the commit message:
   `Add project notes`
6. Confirm the merge, then check that the PR is marked **Merged**.

## Screenshots

Save genuine screenshots of the actual Git Bash / GitHub screens in `scr/`.
See `scr/SCREENSHOT_CHECKLIST.txt` for the required evidence list.
Do not use mock or recreated screenshots as evidence.
