
a = []
a.append(0.5)
a.append(0.075)
print(a)

n = 1
a2n = 0
for i in range(0, n+1,):
    for j in range(n, -1,-1):
        if i + j == n:
            a2n += a[i] * a[j]
            #print(a[i],a[j])
            #print(i, j)

print(a2n)
a3n = 0
for i in range(0, n+1,):
    for j in range(n, -1,-1):
        if i + j == n:
            a3n += (a[i]**2) * a[j]
            #print(a[i],a[j])
            #print(i, j)
print(a3n)