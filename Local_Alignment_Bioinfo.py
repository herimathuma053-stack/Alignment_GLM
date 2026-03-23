#Local Alignment
D1 = 'ATCTCGTATGA'
D2 = 'GTCTATCAC'

m=5
mm=-2
g=-1
l=[]
ll=[]
#Forming of Scoring and Traceback matrices
for i in range(0,len(D2)+1):
    if (i<1):                                   #1st row initiation
        l2 = [0]
        for j in range(1,len(D1)+1):
            l2.append(0)
        l.append(l2)
        l10=[]
        for i in l2:
            if l2[i]==0:
                l10.append(str(i))
            else:
                l10.append(str(i))
        ll.append(l10)
    elif (i > 0):                               #other rows formation
        l3 = []
        l4 = []
        l3.append(0)
        l4.append(str(0))
        for k in range(1,len(D1)+1):
            lv=l3[k-1]+g
            tr=l[i-1]
            tv=tr[k]+g
            dv=0
            if D2[i-1]==D1[k-1]:
                dv=tr[k-1]+m
            elif D2[i-1]!=D1[k-1]:
                dv=tr[k-1]+mm
            l3.append(max(0,lv, tv, dv))
            if max(0,lv,tv,dv)==0:
                l4.append(str(0))
            elif max(0,lv,tv,dv)==lv==tv==dv:
                l4.append(str(lv)+'<'+'d'+'^')
            elif max(0,lv, tv, dv) == tv==lv:
                l4.append(str(tv) + '^'+'<')
            elif max(0,lv, tv, dv) == dv==tv:
                l4.append(str(dv) + 'd'+'^')
            elif max(0,lv, tv, dv) == lv==dv:
                l4.append(str(lv) + '<'+'d')
            elif max(0,lv, tv, dv) == lv:
                l4.append(str(lv) + '<')
            elif max(0,lv, tv, dv) == tv:
                l4.append(str(tv) + '^')
            elif max(0,lv, tv, dv) == dv:
                l4.append(str(dv) + 'd')

        l.append(l3)
        ll.append(l4)

for z in l:                                         #printing the matrices
    print(z)
print('\n')

for y in ll:
    print(y)
maxi=0                                              #finding the maximum value in matrix
x1=0
y1=0
for i in range(0,len(l)):
    for j in range(0,len(l[i])):
        if l[i][j]>maxi:
            maxi=l[i][j]
            x1=i
            y1=j
DNA1=[]                                             #traceback of matrix
DNA2=[]
i=y1
j=x1
print(i)
print(j)
while (i!=0 and j!=0):
    if 'd' in ll[j-1][i-1]:
        DNA1.append(D1[i-2])
        DNA2.append(D2[j-2])
        i=i-1
        j=j-1
    elif '<' in ll[j-1][i-1]:
        DNA1.append(D1[i-2])
        DNA2.append('-')
        i=i-1
        j=j
    elif '^' in ll[j-1][i-1]:
        DNA1.append('-')
        DNA2.append(D2[j-2])
        i=i
        j=j-1
    else:
        break
DNA11=[]
DNA22=[]
for i in range(len(DNA1)-1,-1,-1):
    DNA11.append(DNA1[i])
for i in range(len(DNA2)-1,-1,-1):
    DNA22.append(DNA2[i])

print(' '.join(DNA11))
print(' '.join(DNA22))




