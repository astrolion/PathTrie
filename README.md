# PathTrie

A folder-based Trie data structure implementation in Python. Each character of a string is represented as a nested folder on the file system.

## Features

- **Insert**: Add strings to the Trie, creating a corresponding folder hierarchy.
- **Query**: Check if a string exists in the Trie.
- **Query All**: Retrieve all strings stored in the Trie.
- **Delete**: Remove strings and clean up unused folders.

## Usage

### Running the Interactive CLI

```bash
python main.py
```

Commands:
- `insert <word>`
- `query <word>`
- `query_all`
- `delete <word>`
- `exit`

### Running Tests

```bash
python -m unittest discover tests
```

## Structure

- `path_trie/`: Contains the Trie implementation.
- `tests/`: Contains unit tests.
- `main.py`: Entry point for the interactive CLI.
