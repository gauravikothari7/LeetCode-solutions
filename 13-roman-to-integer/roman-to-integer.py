
class Solution:
    def romanToInt(self, s: str) -> int:
        values = [0] * 26

        values[ord('I') - 65] = 1
        values[ord('V') - 65] = 5
        values[ord('X') - 65] = 10
        values[ord('L') - 65] = 50
        values[ord('C') - 65] = 100
        values[ord('D') - 65] = 500
        values[ord('M') - 65] = 1000

        total = 0

        for i in range(len(s)):
            curr = values[ord(s[i]) - 65]

            if i < len(s) - 1 and curr < values[ord(s[i + 1]) - 65]:
                total -= curr
            else:
                total += curr

        return total

