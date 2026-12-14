#Problem J2 Olympic Scores
S1 = int(input())
S2 = int(input())
S3 = int(input())
S4 = int(input())
S5 = int(input())
D = int(input())
list = [S1, S2, S3, S4, S5]
ordered = sorted(list)
print(sum(ordered[1:4]*D))
