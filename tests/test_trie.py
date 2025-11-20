import unittest
import shutil
import os
from path_trie.trie import PathTrie

class TestPathTrie(unittest.TestCase):
    def setUp(self):
        self.test_dir = "test_trie_data"
        if os.path.exists(self.test_dir):
            shutil.rmtree(self.test_dir)
        self.trie = PathTrie(self.test_dir)

    def tearDown(self):
        if os.path.exists(self.test_dir):
            shutil.rmtree(self.test_dir)

    def test_insert_and_query(self):
        self.trie.insert("hello")
        self.assertTrue(self.trie.query("hello"))
        self.assertFalse(self.trie.query("hell")) # Prefix, not word
        self.assertFalse(self.trie.query("helloo"))

    def test_nested_insert(self):
        self.trie.insert("test")
        self.trie.insert("testing")
        self.assertTrue(self.trie.query("test"))
        self.assertTrue(self.trie.query("testing"))

    def test_delete_leaf(self):
        self.trie.insert("apple")
        self.assertTrue(self.trie.query("apple"))
        self.trie.delete("apple")
        self.assertFalse(self.trie.query("apple"))

    def test_delete_prefix_word(self):
        self.trie.insert("ant")
        self.trie.insert("anteater")
        self.assertTrue(self.trie.query("ant"))
        self.assertTrue(self.trie.query("anteater"))
        
        self.trie.delete("ant")
        self.assertFalse(self.trie.query("ant"))
        self.assertTrue(self.trie.query("anteater"))

    def test_delete_super_word(self):
        self.trie.insert("ant")
        self.trie.insert("anteater")
        
        self.trie.delete("anteater")
        self.assertFalse(self.trie.query("anteater"))
        self.assertTrue(self.trie.query("ant"))

    def test_delete_non_existent(self):
        self.assertFalse(self.trie.delete("ghost"))

    def test_query_all(self):
        words = ["apple", "ant", "bat", "ball"]
        for word in words:
            self.trie.insert(word)
        
        result = self.trie.query_all()
        self.assertEqual(len(result), len(words))
        self.assertCountEqual(result, words)

if __name__ == '__main__':
    unittest.main()
