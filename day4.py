Name="nemy"
Age=20
Height=16.5
Gender="female"

#Name=input("what is your name: ")
Age=int(input("what is your age>>"))
#Height=float(input("what is your height"))
#Gender=input("You are a female")
#Gender=bool(Gender)
   
#print("Name=" , Name , " of type " , type(Name) )
#print("Name=" , Age , " of type " , type(Age) )
#print("Name=" , Height , " of type " , type(Height) )
#print("Name=" , Gender , " of type " , type(Gender) )

if Age <= 2:
	print("infant")
elif Age<= 5:
    print("todler")
elif Age<=12:
	print("child")
elif Age<=19:
	print("teen")
elif Age<=70:
	print("adult")
elif Age<=150:
	print("senior")
else:
	print("you do not exist")
	
	
if Height>=18 and Gender=="female":
    print(" qualified! ")
elif Age>=20 or Gender=="female":
    print(" qualified! ")
else:
    print(" Not qualified! ")
    
	
	
	
