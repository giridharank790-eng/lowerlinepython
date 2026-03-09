
names = ["hari", "naveen", "jack", "jessica", "Arun"]
marks = [[78, 80, 75, 70, 77], [85, 88, 82, 80, 85], [92, 90, 88, 95, 90], [86, 84, 88, 90, 87], [72, 70, 75, 73, 70]]
topper = max((sum(m)/500*100, n) for m, n in zip(marks, names))
print("Topper Name:", topper[1], "\nPercentage:", topper[0])
