class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ''
        for word in strs:
            result += f'{len(word)}#{word}'
        return result

    def decode(self, s: str) -> List[str]:
        result = []
        idx = 0
        while idx < len(s):
            j = idx
            word_length = ''
            token = ''
            while s[j] != '#':
                word_length += s[j]
                j += 1
            j += 1
            word_length = int(word_length)
            while word_length > 0:
                token += s[j]
                word_length -= 1
                j += 1
            result.append(token)
            idx = j    
        return result