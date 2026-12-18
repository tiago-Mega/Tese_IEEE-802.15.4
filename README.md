Tese IEEE 802.15.4

This repository serves as the central workspace for the development, integration, and documentation of my thesis project focused on IEEE 802.15.4 communications using GNU Radio.

The project is organized into independent Git repositories connected through Git Submodules. This approach allows each GNU Radio module to maintain its own development history, branches, and remote repository while remaining accessible through a single central repository.

Repository Architecture

The main repository acts as an integration point for the different components of the project.

text
Tese_IEEE-802.15.4/
│
├── gr-advqopsk/             # Git submodule
├── gr-bladeRF/              # Git submodule
├── gr-foo/                  # Git submodule
├── gr-ieee802-15-4_tmega/   # Git submodule
│
├── documentation/           # Project documentation
├── thesis/                  # Thesis-related materials
├── experiments/             # Experimental results
├── scripts/                 # Auxiliary scripts
│
├── .gitmodules              # Submodule configuration
└── README.md

Git Submodules

Each GNU Radio component is maintained in its own GitHub repository.

Submodules provide the following advantages:

Independent development and version control.
Separate commit histories and branches.
Easier maintenance of individual GNU Radio modules.
Centralized project organization.
Ability to reference specific versions of each component.

The main repository tracks the specific commit associated with each submodule, ensuring reproducibility of the overall project.

Getting Started
1. Clone the Main Repository

To download the main repository and all its submodules:

bash
git clone --recurse-submodules https://github.com/tiago-Mega/Tese_IEEE-802.15.4.git


If the repository has already been cloned without its submodules, initialize them using:

bash
git submodule update --init --recursive

2. Adding a New Submodule

To integrate another independent repository into the project:

bash
git submodule add <repository-url> <directory-name>


For example:

bash
git submodule add https://github.com/tiago-Mega/gr-foo.git gr-foo


After adding the submodule, commit the changes:

bash
git add .gitmodules gr-foo
git commit -m "Add gr-foo as a submodule"
git push origin main

Managing Submodules
Updating an Individual Submodule

To retrieve the latest changes from a submodule's configured remote branch:

bash
cd gr-foo
git pull origin main


After updating the submodule, return to the main repository:

bash
cd ..


The main repository will detect that the submodule now references a different commit.

Commit this updated reference:

bash
git add gr-foo
git commit -m "Update gr-foo submodule reference"
git push origin main

Updating All Submodules

To update all submodules to their latest configured remote revisions:

bash
git submodule update --remote --recursive


Then commit the updated references in the main repository:

bash
git add .
git commit -m "Update submodules"
git push origin main

Checking Submodule Status

To inspect the current commit associated with each submodule:

bash
git submodule status


To inspect the status of all repositories:

bash
git status

Development Workflow

Each submodule is an independent Git repository.

To make changes to a specific component:

Navigate to the corresponding submodule.
Modify the source code.
Commit the changes.
Push the changes to its own GitHub remote.
Return to the main repository.
Commit the updated submodule reference.

Example:

bash
cd gr-foo

git add .
git commit -m "Implement new functionality"
git push origin main

cd ..

git add gr-foo
git commit -m "Update gr-foo reference"
git push origin main


This workflow keeps the development history of each component independent while allowing the main repository to track the integrated project version.

Large Files and Experimental Data

Large experimental datasets, such as GNU Radio complex float (.cf32) recordings, should generally not be stored directly in the main Git repository.

GitHub imposes a 100 MB file-size limit for regular Git objects.

For example, large IQ recordings can be stored separately using:

University storage servers.
Google Drive or other cloud storage.
Dedicated research data repositories.
Git Large File Storage (Git LFS), when version control of large files is required.

To prevent accidental tracking of .cf32 recordings, add the following rule to .gitignore:

gitignore
# GNU Radio IQ recordings
*.cf32


This keeps large experimental datasets separate from the source code while allowing the necessary files to remain available locally.

Project Goals

The main objectives of this repository are:

Develop and integrate GNU Radio modules related to IEEE 802.15.4.
Maintain independent and reusable implementations of communication components.
Organize experimental code and research materials.
Facilitate reproducibility through version-controlled submodules.
Centralize the development environment and documentation for the thesis.
License and References

Each submodule retains its own licensing conditions and development history.

Please refer to the individual repositories for their respective licenses and documentation.