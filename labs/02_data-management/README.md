This content is released under the terms of the [Creative Commons Attribution Share Alike 4.0 International license](https://creativecommons.org/licenses/by-sa/4.0/).

> [!IMPORTANT]
> This lab is not ready. Please do not start working on it until it is ready.

# Your first Git merging

> [!NOTE]
> This section is only relevant if you are following OpenReproLab while we create its content during the 2026-2027 school year. If you are working on OpenReproLab a posteriori, these steps are not necessary. You should read this section anyway for your own information.

Consider these four facts:

 - You worked on lab 01 a month ago in your own Git branch (for instance `user/sarah`). At this time, lab 02 did not exist yet.
 - Since then we created the content for lab 02.
 - You want to keep working in your own Git branch, without loosing your lab 01 work.
 - You cannot find (yet) the content of lab 02 in your own Git branch.

Let us solve all this with a small number of Git command ! First let us think about the state of the OpenReproLab Git repository, it currently look something like this:

![Illustration of a Git commit history with a main branch and two other branches (named user/sarah and user/karim), both branching off of the main branch. The commit messages that are shown illustrate what we may typically see in the official OpenReproLab repository](assets/fig_git-commit-history-and-merge_1.png)

A while ago, the OpenReproLab team started working on the OpenReproLab Git repository and made a few commits until lab 01 was ready. Then a branch was created for each OpenReproLab user. At this point, everyone had the same content on their branch: the unmodified lab 01 material. Then you all started to work on lab 01. You therefore added commits on your respective branches. These commits are unique to your branch and are neither on the main branch or on other students' branches. In the meantime, the OpenReproLab team worked on lab 02. In this process, commits were added to the main branch with lab 02 material, and this lab 02 material is currently nowhere to be seen on the students' branches.

Now run the following commands:

```sh
# First make sure that your user branch is clean:
#  - Commit anything you want to keep.
#  - Discard changes you don't want to keep (using command `git restore`)

# Next switch to the main branch
git checkout main

# Then pull the most recent version of the main branch
# from Github or Gitlab
git pull origin main

# Then switch back to your own branch
git checkout user/sarah

# Then merge the main branch into your own branch
git merge main
```

Git will look at the files in your own branch as well as the files in the main branch and merge these in a new commit so that you end up with the latest modifications from both of these branches. This works well unless the same part of the same file has been modified in both branches being merged. Since the OpenReproLab team refrains from changing sensitive lab material after release, and since you (should) refrain from modifying lab material that you are not asked to modify, the merging should work.

> [!IMPORTANT]
> In computer science, something goes wrong everytime someone says "This should work". Ask an instructor or a peer if the process above does not work.

Once this is done, you will have, in your branch:

 - All you work from lab 01
 - All the latest material for lab 02

You can now carry on with lab 02!

This process is illustrated for imaginary user Sarah in the two figures below.

![Illustration of a Git merge commit, building on the previous figure showing a Git history that we may typically see in the official OpenReproLab repository](assets/fig_git-commit-history-and-merge_2.png)

![Illustration of a user carrying on with the work on lab 02, building on the previous figure showing a merge commit in a Git history that we may typically see in the official OpenReproLab repository](assets/fig_git-commit-history-and-merge_3.png)

# FAIR principles for data

Let us first start with [a multiple-choice questionnaire on FAIR principles as applied to data](./questionnaire-on-fair.md). Select the correct answer(s) by adding a lower-case x in the corresponding boxes. Push the updated file to Github/Gitlab to check your answers.

# Data formats for the Geosciences

The remainder of this lab takes place in the Jupyter notebook named [data-format-and-FAIRness.ipynb](./data-format-and-FAIRness.ipynb). Open it and follow the instructions there. Commit and push your notebook to Github/Gitlab to check your answers.
