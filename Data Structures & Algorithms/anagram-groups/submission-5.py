class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sorted_dict = {}
        result = []
        for word in strs:
            sorted_word = sorted(word)
            sorted_word_string = "".join(sorted_word)
            if sorted_word_string not in sorted_dict:
                sorted_dict[sorted_word_string] = []
            sorted_dict[sorted_word_string].append(word)
        
        for group in sorted_dict.values():
            result.append(group)
        
        return result