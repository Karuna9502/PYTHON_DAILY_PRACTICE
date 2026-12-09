nums = [[7,9,2,3],[20,8,0,10],[29,0,-10,5],[4,14,6,7]]
# rows = len(nums)
# cols = len(nums[0])
# result = [[0]* rows for _ in range(0,cols)]
# for i in range(0,rows):
#     for j in range(0,cols):
#         if nums[i][j] == 0:
#             result[i][j]
            
# def markinfinity(matrix,row,cols):
#     r = len(matrix)
#     c = len(matrix[0])
#     for i in range(0,r):
#         if matrix[i][cols] != 0:
#             matrix[i][cols] = float("inf")
#     for j in range(0,c):
#         if matrix[row][j] != 0:
#             matrix[row][j] = float("inf")
# def setzero(matrix):
#     r = len(matrix)
#     c = len(matrix[0])
#     for i in range(0,r):
#         for j in range(0,c):
#             if matrix[i][j] == 0:
#                 markinfinity(matrix,i,j)
#     for i in range(0,r):
#         for j in range(0,c):
#             if matrix[i][j] == float("inf"):
#                 matrix[i][j] = 0
# nums = [[7,9,2,3],[20,8,0,10],[29,0,-10,5],[4,14,6,7]]
# setzero(nums)
# print(nums)


def setmatrixzero(nums):
    r = len(nums)
    c = len(nums[0])
    rowtrack = [0 for _ in range(r)]
    coltrack = [0 for _ in range(c)]
    for i in range(0,r):
        for j in range(0,c):
            if nums[i][j] == 0:
                rowtrack[i] = -1 
                coltrack[j] = -1 
    for i in range(0,r):
        for j in range(0,c):
            if rowtrack[i] == -1 or coltrack[j] == -1:
                nums[i][j] = 0 
nums = [[7,9,2,3],[20,8,0,10],[29,0,-10,5],[4,14,6,7]]
setmatrixzero(nums)
print(nums)
