class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        stri=""
        for w in words:
            stri+=w
            if stri==s:
                return True
            if len(stri)>=len(s):
                return False
        return False