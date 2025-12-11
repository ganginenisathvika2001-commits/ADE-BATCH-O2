for i in range(0,10):
  print(1)

  for i in range(1,20):
      if i==10:
         continue
      else:
         print(i)

 for i in range(1,10):
    if i==7:
       break
    else:
       print(i)


i=1
while i<=10:
   print(i)
   i=i+1

   for i in range(1,11):
      print(3,'*',i,'=',3*i)


   for i in range(2,8):
     for j in range(1,11):
      print(i,'*',j,'=',i*j)
         

     for i in range(1,6):
        for j in range(1,11):
           print(f"{i}*{j}={i*j}")
                    

      for i in range(1,10):
        print(f"{4}*{i}={4*i}")