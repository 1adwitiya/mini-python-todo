# Mini Python Todo App

A small command-line todo app written in Python. It stores tasks in a local JSON file, so you can add, complete, and remove tasks without installing any extra packages.

## Features

- Add tasks
- List tasks
- Mark tasks as done
- Remove tasks
- Save data locally in `tasks.json`

## Run It

```bash
python app.py list
python app.py add "Learn GitHub basics"
python app.py done 1
python app.py remove 1
```

## Example

```bash
python app.py add "Finish my first Python project"
python app.py add "Upload it to GitHub"
python app.py list
```

## Run Tests

```bash
python -m unittest
```

## Why This Is Good For GitHub

This is a clean starter project because it has:

- working code
- a README
- tests
- simple file structure

You can later improve it by adding due dates, priorities, or a nicer terminal UI.
