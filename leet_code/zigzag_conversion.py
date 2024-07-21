class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s

        if numRows == 2:
            return s[0::2] + s[1::2]

        rows = ["" for row in range(numRows)]

        i = 0
        t = numRows
        while i < len(s):
            if t == numRows:
                t -= 1
                for j, row in enumerate(rows):
                    rows[j] += s[i]
                    i += 1
                    if i >= len(s):
                        break
            else:
                rows[t - 1] += s[i]
                i += 1
                t = numRows if t == 2 else t - 1

        return_str = ""
        for row in rows:
            return_str += row

        return return_str


if __name__ == "__main__":
    sol = Solution()
    sol.convert("ABCDEF", 2)
