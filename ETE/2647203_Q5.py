n,W = input("Enter no of items and bag size :").split()
n = int(n)
W = int(W)

itm = [()]*n
for i in range(n):
    m, v = input("M V   ").split(" ")
    m = int(m)
    v = int(v)
    itm[i] = (v/m,m,i)

itm.sort()
val = 0
while W > 0 :
    if W>=itm[0][1]:
        W -= itm[0][1]
        val += itm[0][1]*itm[0][0]
        print(f"Item{itm[0][2]} : ratio: {itm[0][0]}, faraction 1.00 ")
    else:
        val+= itm[0][1]*W
        print(f"Item{itm[0][2]} : ratio: {itm[0][0]}, faraction {W/itm[0][1]} ")
        W=0
print("Maximum value: ", val)