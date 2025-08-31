numberlargest=int(input("enter the largest number"))
numbersmallest=int(input("enter the smallest number"))
while numbersmallest:
    numberStore=numbersmallest
    numbersmallest=numberlargest % numbersmallest
    numberlargest=numberStore
print("HCF is: ",numberlargest)