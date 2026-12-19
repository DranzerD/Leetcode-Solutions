class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        prefix = []
        target_len = len(s)
        cur_len = 0

        for word in words:
            prefix.append(word)
            cur_len += len(word)
            if cur_len > target_len:
                return False
            if cur_len == target_len:
                return "".join(prefix) == s

        return False
