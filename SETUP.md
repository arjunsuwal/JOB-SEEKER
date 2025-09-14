# Project Setup
# Create a project setup

- need to use pipx to install poetry
- to install pipx go to 

https://github.com/pypa/pipx

# install poetry

- once you install pipx, you can install poetry

pipx install poetry


# Creat pyproject.toml file


# Make sure to have python version 11 or lower

- poetry does not work for version 12 or 13 current

- First, make sure you have the version
pyenv install 3.11.9  # or 3.10.13

- Then tell Poetry to use it for this project
poetry env use 3.11

# Install dependencies and create virutal environment
- This command is used to install the dependencies from your pyproject.toml and poetry.lock, but without installing your own package (i.e., the project itself) into the environment.
- the no-root option skips installing your own project package into the environment

poetry install --no-root

# Run virtual environment
- you are now in a virtual environment
- you can check by running this command
# This if for MAC
source $(poetry env info --path)/bin/activate

# This is for Windows
& "$(poetry env info --path)/Scripts/activate.ps1"

# Set interpreter path

- get path by running this command
poetry env info --path

- open command pallete
CMD+SHIFT+P

- type and select: "Python: Select Interpreter".

- then click "Enter interpreter path".
- past path and then choose path
