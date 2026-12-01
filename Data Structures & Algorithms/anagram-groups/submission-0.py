class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sorted_to_word = {}
        anagrams = []

        for word in sorted(strs):
            sorted_word = "".join(sorted(word))
            
            if sorted_word in sorted_to_word:
                sorted_to_word[sorted_word].append(word)
            else:
                sorted_to_word[sorted_word] = [word]
        
        return list(sorted_to_word.values())