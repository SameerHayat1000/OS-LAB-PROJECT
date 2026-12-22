# Task Manager CLI

A simple Python command-line Task Manager application.

## Features

- Add new tasks
- View all tasks
- Mark tasks as completed
- Delete tasks
- Store tasks in JSON format

## Requirements

- Python 3
- pip

## Installation

Clone the repository:

    git clone https://github.com/SameerHayat1000/OS-LAB-PROJECT.git

Navigate to the project:

    cd task-manager-ci

Create a virtual environment:

    python3 -m venv .venv

Activate it:

    source .venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

## Usage

Add a task:

    python task_manager.py add "Complete OS project"

View tasks:

    python task_manager.py list

Complete a task:

    python task_manager.py complete 1

Delete a task:

    python task_manager.py delete 1

## Run Tests

    python -m pytest -v

## CI Pipeline

GitHub Actions will automatically check,
test and package the application whenever
code is pushed to the repository.

## Pull Request CI Demonstration

This change verifies that GitHub Actions also runs when a pull request is opened against the main branch.
