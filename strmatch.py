def stringMatching(str):
    result=[]
    for i in range(len(str)):
        for j in range(len(str)):
            if i!=j :
                if  str[i] in str[j]:
                  result.append(str[i])
                  break
    return result
str=["erenyeager","eren","leviackerman","ackerman"]
print(stringMatching(str))           

        