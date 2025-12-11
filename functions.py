def add(a,b):
    return a+b


# print(add(2,5))
print(add(100,100))


def multiplication(x,y):
    return x*y

#print(multiplication(10,20))
print(multiplication(10,2))

is_even=lambda num:True if num%2==0 else False

print(is_even(20))
print(is_even(17))
nums=[1,2,3,4,5,6,7,8,9,10]
even_nums=list(filter(lambda num:num%2==0,nums))
print(even_nums)

nums=[1,3,2,4,6]
square=list(map(lambda square:square**2,nums))
print(square)

names= ['sathvi','kishore','keerthy','brihathi','layansh','saanvi']
input=list(filter(lambda x:len(x)>6,names))
print(input)

names=['alekya','sathvi','sahithi','keerthy','kishore']
words=list(filter(lambda name:name.startswith('s'),names))
print(words)

names=['alekya','sathvi','sahithi','keerthy','kishore']
words=list(map(lambda name:name.upper(),names))
print(words)

nums=[1,3,4,5,6]
add=list(map(lambda x:x+5,nums))
print(add)


