class TrieNode:
	def __init__(self):
		self.children = {}
		self.end_of_string = False

class Trie:
	def __init__(self):
		self.root = TrieNode()
	
	# time O(M)
	def insert(self, word):
		current = self.root
		for char in word:
			node = current.children.get(char)
			if node is None:
				node = TrieNode()
				current.children.update({char: node})
			current = node
		current.end_of_string = True
	
	# time O(M), space O(1)
	def search(self, word):
		current = self.root
		for char in word:
			node = current.children.get(char)
			if node is None:
				return False
			current = node
		if current.end_of_string is True:
			return True

		return False


def delete_trie_word(root, word, index):
	char = word[index]
	current = root.children.get(char)
	can_be_deleted = False

	if len(current.children) > 1:
		delete_trie_word(current, word, index+1)
		return False
	
	if index == len(word) - 1:
		if len(current.children) >= 1:
			current.end_of_string = False
			return False
		else:
			root.children.get(char)
			return True
	if current.end_of_string is True:
		delete_trie_word(current, word, index+1)
		return False
	can_be_deleted = delete_trie_word(current, word, index+1)
	if can_be_deleted is True:
		root.children.pop(char)
		return True
	else:
		return False
	

trie = Trie()
trie.insert("App")
trie.insert("Appl")
delete_trie_word(trie.root, "App", 0)
print(trie.search("App"))