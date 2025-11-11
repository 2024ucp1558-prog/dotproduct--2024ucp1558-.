print("hello")
v1 = list(map(int, input("enter first vector:").split()))
v2 = list(map(int, input("enter second vector:").split()))

if len(v1) != len(v2):
                 print("Error")
                 
else :
      p=0
      k= v1[0]/v2[0]
      k=m
      flag=0
      for i in range(len(v1)):
      		p+=v1[i]*v2[i]
      		m=v1[i]/v2[i]
      		if m!= k:
      			flag=1
      		
      print("dot product= ",p)
      if flag == 1:
      		print("parallel")
      



