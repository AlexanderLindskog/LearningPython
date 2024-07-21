class Solution:
    def longestPalindrome(self, s: str) -> str:
        longest_str = s[0]
        ln = 1

        for mid, letter in enumerate(s):
            start = mid - ln + 1
            stop = mid + ln

            if stop >= len(s):
                break
            if start < 0:
                continue

            if s[start:mid+1] == s[stop:mid:-1]:
                add = 1

                while start >= add and stop + add < len(s) and s[start-add] == s[stop+add]:
                    add += 1

                longest_str = s[start-add+1:stop+add]
                ln += add-1

        for mid, letter in enumerate(s):
            start = mid - ln
            stop = mid + ln

            if stop >= len(s):
                break
            if start < 0:
                continue

            if s[start:mid] == s[stop:mid:-1]:
                add = 1

                while start >= add and stop + add < len(s) and s[start-add] == s[stop+add]:
                    add += 1

                longest_str = s[start-add+1:stop+add]
                ln += add-1

        return longest_str


if __name__ == "__main__":
    word = "ababababababa"
    long = Solution()
    long.longestPalindrome(word)
