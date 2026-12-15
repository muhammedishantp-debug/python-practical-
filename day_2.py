#num = [10, 20, 30, 40, 50 ]
#print(num)

#num.append(60)
#print(num)

#num.remove(30)
#print(num)

#num.pop(3)
#print(num)

#nums = [30, 50, 10 , 20 , 40, 60]
#nums.sort()
#print(nums)

#nums = [30, 50, 10 , 20 , 40, 60,40]
#nums.sort(reverse=True)
#print(nums)


#num1=num.copy()
#num1.append(20)
#print(num1)

#num.append(70)
#num.sort()
#print(num)

#num2 = num.count(70)
#print(num2)

#sum=0
#for i in range(len(num)):
#    print(i ,"==", num[i])
 #   sum+= num[i]
    
#print(sum)


#arr=[10, 9 , 8, 7, 6, 5, 4]
#arr1=[]
#for i in arr:
#    arr1.append(i*2)
#print(arr1)

# val= 0
# while val != 0:
#     print(val)
#     val +=1


#for i in range(1, 16):
#    if i % 2 == 0:
#      print(i)


#for i in range(1, 16):
#    if i % 2 == 1:
#     print(i)



#arr=[10, 9 , 8, 7,6, 5, 4]
#listcomp=[ x for x in arr if x %2==0 ]
#print(listcomp)

#listcompp=[x*2  for x in arr ]
#print(listcompp)



#def num(value):
#  if value>0:
#    print("postive")
#  elif value<0:
#     print("negative")
#  else:
#    print("the value is 0")

#num(1)  

#class Oops:
#    def __init__(self,name,age):
#        self.name = name
#        self.age = age 

#values= Oops("ishan",22)
#values1=Oops("ishan2",23)
#print(values.age)

#print(type(arr))

#class car:
#    def __init__(self,brand,model):
#        self.brand = brand
#        self.model = model
#
#    def what_name(self):
#        return self.brand
    

#car1= car("Benz","xuv")
#car2=car("toyota","inova")
#car3=car("bmw","M4")
#print(car1.model)  
#print(car2.brand)
#print(car3.brand) 
#print(car1.what_name())

from abc import  ABC,abstractmethod


class Calculator(ABC):
    def add(self, a, b):
        print("Addition:", a + b)
    @abstractmethod
    def subtract(self):
        pass

    def multiply(self, a, b):
        print("Multiplication:", a * b)

    def divide(self, a, b):
        print("Division:", a / b)




class child( Calculator):
    def exmp():
        print("hello")
    def subtract(self,val):
        print(val)
# c1 = Calculator()

# c1.add(20, 10)
# c1.subtract(20, 10)
# c1.multiply(20, 10)
# c1.divide(20, 10)


c2=child()
c2.add(20,30)
c2.subtract("hello")


##privet, protect,public


class main:
    def __init__(self,value,name,pin):
        self.value= value
        self._name= name
        self.__pin = pin 
    def find_pin(self,code):
        if code == 111:
            return self.__pin

  
call= main(1000,"abc",1228)
print(call.value)
print(call._name)
print(call.find_pin(111))



















    











