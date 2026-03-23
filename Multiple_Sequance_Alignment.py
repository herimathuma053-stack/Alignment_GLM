#D1 = 'GGGTGCCAGGTGGCCGGCAAGAAGTGTGGCCTGCAGGGCTTTGATGGCATCGTGTGA'
#D2 = 'GGTGCCAGGTGGCCGGCGAAGTGCGGCTTGCAGGACGACGGCATCGTGTGA'
#I1=input('Enter seq 1: ')
#I2=input('Enter seq 2: ')
l=[]
aligned_seqs=[]
scory=[]
while True:
   l2=input('Enter seq: ')
   if len(l2)==0:
       break
   l.append(l2)
print(l)

def GSA(D1,D2):
    scores=[]
    m=1
    mm=-2
    g=-1
    l=[]
    ll=[]
    for i in range(0,len(D2)+1):
        if (i<1):
            l2 = [0]
            for j in range(1,len(D1)+1):
                l2.append(l2[j-1]+g)
            l.append(l2)
            l10=[]
            for i in l2:
                if i<0:
                    l10.append(str(i)+'<')
                else:
                    l10.append(str(i))
            ll.append(l10)
        elif (i>0):
            l3=[]
            l4=[]
            l3.append(0+(g*i))
            l4.append(str(0+(g*i))+'^')
            for k in range(1,len(D1)+1):
                lv=l3[k-1]+g
                tr=l[i-1]
                tv=tr[k]+g
                dv=0
                if D2[i-1]==D1[k-1]:
                    dv=tr[k-1]+m
                elif D2[i-1]!=D1[k-1]:
                    dv=tr[k-1]+mm
                l3.append(max(lv, tv, dv))
                if max(lv,tv,dv)==lv==tv==dv:
                    l4.append(str(lv)+'<'+'d'+'^')
                elif max(lv, tv, dv) == tv==lv:
                    l4.append(str(tv) + '^'+'<')
                elif max(lv, tv, dv) == dv==tv:
                    l4.append(str(dv) + 'd'+'^')
                elif max(lv, tv, dv) == lv==dv:
                    l4.append(str(lv) + '<'+'d')
                elif max(lv, tv, dv) == lv:
                    l4.append(str(lv) + '<')
                elif max(lv, tv, dv) == tv:
                    l4.append(str(tv) + '^')
                elif max(lv, tv, dv) == dv:
                    l4.append(str(dv) + 'd')

            l.append(l3)
            ll.append(l4)

    for z in l:
        print(z)
    print('\n')
    for y in ll:
        print(y)
    DNA1=[]
    DNA2=[]
    i=len(D1)+1
    j=len(D2)+1
    scory.append(ll[j-1][i-1])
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
    aligned_seqs.append(' '.join(DNA11))
    aligned_seqs.append(' '.join(DNA22))
    print(scores)

#I Global Sequnace Alignment of every combination of Sequnces
for i in range(len(l)):
    for j in range(len(l)):
        if i!=j:
            GSA(l[i],l[j])
print(scory)
scory_table=[]

#I-i Cleaning the list of high scores from symbols
scory2=[]
for i in scory:
    if '<^d' in i:
        scory3=i.split('<^d')
        scory2.append(scory3[0])
    elif '<d' in i:
        scory3=i.split('<d')
        scory2.append(scory3[0])
    elif '^<' in i:
        scory3=i.split('^<')
        scory2.append(scory3[0])
    elif '^d' in i:
        scory3=i.split('^d')
        scory2.append(scory3[0])
    elif '<' in i:
        scory3=i.split('<')
        scory2.append(scory3[0])
    elif 'd' in i:
        scory3=i.split('d')
        scory2.append(scory3[0])
    elif '^' in i:
        scory3=i.split('^')
        scory2.append(scory3[0])

#II Knowing the best sequance by summing the scores
for i in range(0,len(scory2),len(l)-1):
       scory_table.append(scory2[i:i+len(l)-1])
print(scory_table)

scory_total=[]
def summer(l):
    summy=0
    for i in l:
        summy=summy+int(i)
    scory_total.append(summy)


for i in scory_table:
    summer(i)
print(scory_total)
print(aligned_seqs)
print(len(aligned_seqs))

maxxi = max(scory_total)

## Getting the best Sequnce
k=1
for i in scory_total:
    if i==maxxi:
        break
    k=k+1

## Knowing the best subalignment
scory_total3=[]
scory_total2=scory_table.pop(k-1)
for i in scory_total2:
        scory_total3.append(int(i))
maxxi2 = max(scory_total3)

## Getting the best sub alignment
z=1
for i in scory_total3:
    if i==maxxi2:
        break
    z=z+1
print('z:',z)

## Getting the set of alignments of best alignments
pre_final=[]
final_seqs=[]
for i in range(0,len(aligned_seqs),2*(len(l)-1)):
       pre_final.append(aligned_seqs[i:i+2*(len(l)-1)])
print(pre_final)
print(len(pre_final))

final_seqs.append(pre_final[k-1])

print(final_seqs)
print(len(final_seqs))

## Listeing the all the alignments of Best aligned Sequance
ultimate=[]
for i in final_seqs:
    for j in i:
        print(j)
        ultimate.append(j)
print('Ultimate',ultimate)

## Paring up the Pairs of best aligned Sequnce with other sequances
pairs=[]
for i in range(0,len(ultimate),2):
    pairs.append(ultimate[i:i+2])
print(pairs)


#III Printing Sequances based on highest score for best alignmed sequance
print('Multiple Sequance Alignment')
for i in range(len(pairs)):
    if i==z-1:
        print(pairs[i][0])
        print(pairs[i][1])
    elif i!=z-1:
        print(pairs[i][1])
