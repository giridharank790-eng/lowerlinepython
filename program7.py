import matplotlib.pyplot as plt

n = int(input("Sem count: "))
per = [float(input(f"Sem {i+1} %: ")) for i in range(n)]
plt.bar(range(1, n + 1), per)
plt.xlabel("Semester")
plt.ylabel("Percentage")
plt.show()
