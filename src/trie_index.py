class TrieNode:
    def __init__(self):
        self.children = {}
        self.student_ids = []

class CompressedTrie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word, student_id):
        node = self.root
        for ch in word.lower():   # ← FIXED: use 'word'
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.student_ids.append(student_id)

    def prefix_search(self, prefix):
        node = self.root
        for ch in prefix.lower():
            if ch not in node.children:
                return []
            node = node.children[ch]
        return self._collect_ids(node)

    def _collect_ids(self, node):
        result = list(node.student_ids)
        for child in node.children.values():
            result.extend(self._collect_ids(child))
        return result
