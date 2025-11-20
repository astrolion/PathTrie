import os
import shutil

class PathTrie:
    """
    A Trie data structure implemented using the file system.
    Each character in a string is represented as a directory.
    """

    def __init__(self, root_dir: str):
        """
        Initialize the PathTrie.

        Args:
            root_dir (str): The root directory for the Trie storage.
        """
        self.root_dir = os.path.abspath(root_dir)
        if not os.path.exists(self.root_dir):
            os.makedirs(self.root_dir)

    def insert(self, word: str) -> None:
        """
        Insert a string into the Trie.

        Args:
            word (str): The string to insert.
        """
        if not word:
            return

        current_path = self.root_dir
        for char in word:
            current_path = os.path.join(current_path, char)
            if not os.path.exists(current_path):
                os.makedirs(current_path)
        
        # Create a marker file to indicate the end of the word
        open(os.path.join(current_path, "_END"), 'a').close()

    def query(self, word: str) -> bool:
        """
        Check if a string exists in the Trie.

        Args:
            word (str): The string to search for.

        Returns:
            bool: True if the string exists, False otherwise.
        """
        if not word:
            return False

        current_path = self.root_dir
        for char in word:
            current_path = os.path.join(current_path, char)
            if not os.path.exists(current_path):
                return False
        
        return os.path.exists(os.path.join(current_path, "_END"))

    def delete(self, word: str) -> bool:
        """
        Delete a string from the Trie.

        Args:
            word (str): The string to delete.

        Returns:
            bool: True if the string was deleted, False if it didn't exist.
        """
        if not self.query(word):
            return False

        # First, remove the end marker
        current_path = self.root_dir
        path_stack = []
        
        for char in word:
            current_path = os.path.join(current_path, char)
            path_stack.append(current_path)
        
        end_marker = os.path.join(current_path, "_END")
        if os.path.exists(end_marker):
            os.remove(end_marker)
        
        # Now traverse back up and remove empty directories
        while path_stack:
            path = path_stack.pop()
            if not os.listdir(path):  # Directory is empty
                os.rmdir(path)
            else:
                # If directory is not empty, we stop deleting up the tree
                break
                
        return True

    def query_all(self) -> list[str]:
        """
        Retrieve all strings stored in the Trie.

        Returns:
            list[str]: A list of all strings in the Trie.
        """
        results = []
        for root, dirs, files in os.walk(self.root_dir):
            if "_END" in files:
                # Construct the word from the path relative to root_dir
                relative_path = os.path.relpath(root, self.root_dir)
                # On Windows, separators might be backslashes, but our "chars" are directory names.
                # If the path is just ".", it means we are at root (empty string?), 
                # but our insert logic creates subdirs. 
                # Let's assume standard behavior: join directory names to form the string.
                # os.path.relpath returns "." for the root itself.
                if relative_path == ".":
                    continue
                    
                # Split the path into components (characters) and join them
                # This handles OS-specific separators correctly
                chars = relative_path.split(os.sep)
                word = "".join(chars)
                results.append(word)
        return results
