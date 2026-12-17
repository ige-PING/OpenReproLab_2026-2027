# Synthesis: ABC of reproducible numerical science

> [!NOTE]
> The reading and viewing list for this lab is available [here](./reading-and-viewing-list.md).

## Git

Git is a useful tool for everyday research work: it helps keep track of all past versions of files without cluttering the file systems with names such as `document_v2.txt`, `document_final.txt`, etc.

Git is useful for reproducibility: it retains a full history of all the files ever committed, along with metadata such as who made changes to which files and when. Besides, a Git commit hash uniquely identifies a specific version of a given file.

Git was initially created with software development in mind, but it can track all kinds of files.

Git and online platforms such as Github and Gitlab are also very helpful when many people collaborate on the same project. This will be the topic of lab 05.

Git is not the only version-control system. There are others such as [mercurial](https://www.mercurial-scm.org/). We chose Git because it is currently the most widely used.

## Fetching data from the Internet

When possible, it is preferable to use scripts rather than web interfaces to download data files. A script:
 - Retains information about the provenance of the data
 - Can be self-documenting
 - Can be version-controlled with Git
 - Can be easily shared with others so that they can reproduce our work (lab 02 will present reproducible ways to share software)

## Organizing Python code

Python Code that is meant to be reused should be packaged into functions (or classes -- but we will not cover this topic in OpenReproLab) inside modules or packages. These can be imported from scripts, from notebooks, or even from other modules/packages.

Notebooks are good as a communication tool to show results and/or to explain a workflow. Scripts and modules are however more convenient for daily work. In particular, modules are the basic construction blocks for more complex software. One should favour using scripts and modules in the absence of a good specific reason to use notebooks instead.

# Other resources

 - [Summary of useful shell commands](https://www.freecodetutorials.com/tutorials/devops/command-line-basics/)
 - [A quick overview of the main Git commands](https://rogerdudler.github.io/git-guide/), for people who already have a basic understanding of Git
 - [Git cheat sheet](https://git-scm.com/cheat-sheet)
