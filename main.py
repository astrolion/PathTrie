import os
import shutil
from path_trie.trie import PathTrie

def interactive_mode(trie):
    print("\n--- PathTrie Interactive Mode ---")
    print("Commands: insert <word>, query <word>, delete <word>, query_all, exit")
    
    while True:
        try:
            command_input = input("\n> ").strip().split()
            if not command_input:
                continue
            
            cmd = command_input[0].lower()
            
            if cmd == "exit":
                print("Exiting...")
                break
            
            if cmd == "query_all":
                results = trie.query_all()
                print(f"All words: {results}")
                continue
            
            if len(command_input) < 2:
                print("Error: Missing argument. Usage: <command> <word>")
                continue
                
            word = command_input[1]
            
            if cmd == "insert":
                trie.insert(word)
                print(f"Inserted '{word}'")
            elif cmd == "query":
                exists = trie.query(word)
                print(f"Query '{word}': {exists}")
            elif cmd == "delete":
                deleted = trie.delete(word)
                if deleted:
                    print(f"Deleted '{word}'")
                else:
                    print(f"'{word}' not found")
            else:
                print(f"Unknown command: {cmd}")
                
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"An error occurred: {e}")

def main():
    # Define the root directory for the Trie
    root_dir = "trie_data"
    
    # Clean up previous run if exists (optional, maybe we want persistence now?)
    # keeping it for fresh start as per previous logic, or maybe we should remove it to allow persistence?
    # The user didn't ask for persistence, but "database" implies it. 
    # However, for a "demo" script, cleaning up is usually safer to avoid confusion.
    # But for an interactive tool, maybe they want to keep data?
    # I'll keep the cleanup for now to ensure a clean state for the session, 
    # but I'll comment it out or make it optional if I were building a real app.
    # For this specific request, I'll stick to the previous pattern but maybe ask or just leave it.
    # Actually, if I run it multiple times, I might want to see previous data. 
    # But the previous code had `shutil.rmtree`. I will keep it to match the "demo" nature unless told otherwise.
    
    if os.path.exists(root_dir):
        shutil.rmtree(root_dir)

    print(f"Initializing PathTrie in '{root_dir}'...")
    trie = PathTrie(root_dir)

    interactive_mode(trie)

if __name__ == "__main__":
    main()
