class Solution:
    def decryptMessage(self, s: str) -> str:
        result = []
        
        for token in s.split(' '):
            word, key_str = token.split('#')
            shift = int(key_str) % 26
            
            decrypted = ''.join(
                chr((ord(ch) - ord('a') - shift) % 26 + ord('a'))
                for ch in word
            )
            result.append(decrypted)
        
        return ' '.join(result)