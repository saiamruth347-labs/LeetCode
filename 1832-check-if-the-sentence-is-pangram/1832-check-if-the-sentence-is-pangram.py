class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        s1=set(sentence)
        if len(s1)==26:
            return True
        else:
                return False
        