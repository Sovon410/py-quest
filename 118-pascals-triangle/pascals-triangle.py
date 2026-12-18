class Solution:
    def generate(self, row_num: int) -> list[list[int]]:
        if row_num == 1:
            return [[1]]
        
        traingle = [[1] * (i + 1) for i in range(row_num)]
        for i in range(row_num):
            for j in range(1, i):
                traingle[i][j] = traingle[i - 1][j - 1] + traingle[i - 1][j]
        return traingle