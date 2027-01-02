class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        for i in range(len(matrix)):
            for j in range(len(matrix)):
                if i < j:
                    temp = matrix[i][j]
                    matrix[i][j] = matrix[j][i]
                    matrix[j][i] = temp
        for i in range(len(matrix)):
            matrix[i].reverse()
        return matrix

#notes: reverse function modifies the list in place and does not return a new list. Also, use tuple unpacking to swap values in the future. Also modify the for loop range instead of using if statement.
#master of concept: 6/10, learn to spot transpose and reverse solutions.