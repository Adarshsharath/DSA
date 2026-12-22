class Solution:
    def countCharacters(self, words: list[str], chars: str) -> int:
        mp = defaultdict(int)

        for i in chars:
            mp[i] += 1

        count = 0

        for word in words:
            mp_copy = mp.copy()
            valid = True
            for i in word:
                if mp_copy[i] == 0:
                    valid = False
                    break
                else:
                    mp_copy[i] -= 1
            if valid:
                count += len(word)

        return count
                