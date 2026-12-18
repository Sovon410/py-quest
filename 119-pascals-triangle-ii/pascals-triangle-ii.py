class Solution:
    def getRow(self, row_num: int) -> list[int]:
        traingle = [[1] * (i + 1) for i in range(row_num + 1)]
        for i in range(row_num + 1):
            for j in range(1, i):
                traingle[i][j] = traingle[i - 1][j - 1] + traingle[i - 1][j]
        return traingle[row_num]