
'''
def Anagram(s1,s2):
    d1={};d2={}
    if len(s1)==len(s2):
        for i in range(len(s1)):
            if s1[i] not in d1:
                d1[s1[i]]=1
            else:
                d1[s1[i]]+=1
                
            #word2
            if s2[i] not in d2:
                d2[s2[i]]=1
            else:
                d2[s2[i]]+=1
                
        if d1==d2:
            print("anagram")
        else:
            print("not")
                
            
    else:
        print("not a anagram")
                 
    
s1="Heart"
s2="Earth"
Anagram(s1.lower(),s2.lower())
'''

#flames
name1 = input("Enter frist name:")
name2 = input("Enter second name:")


l1 = list(name1)
l2 = list(name2)

for i in l1[:]:
    if i in l2:
        l1.remove(i)
        l2.remove(i)



count = len(l1)+len(l2)

print("Remaining letters count",count)


flames = ["F","L","A","M","E","S"]

index = 0
while len(flames)>1:
    index = (index+count-1)%len(flames)
    flames.pop(index)

result = flames[0]

if result == "F":
    print("Friend")

elif result == "L":
    print("Love")

elif result == "A":
    print("Angry")

elif result == "M":
    print("Marraige")

elif result == "E":
    print("Enemy")
elif result == "S":
    print("Sister")









    



















        
