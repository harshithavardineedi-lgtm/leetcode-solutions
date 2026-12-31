from collections import Counter

class Solution:
    def shortestCompletingWord(self, licensePlate: str, words: List[str]) -> str:
        required = Counter(
            ch.lower() for ch in licensePlate if ch.isalpha()
        )

        answer = ""

        for word in words:
            count = Counter(word.lower())

            if all(count[ch] >= required[ch] for ch in required):
                if answer == "" or len(word) < len(answer):
                    answer = word

        return answer