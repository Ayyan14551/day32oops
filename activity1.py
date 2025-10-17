class a:
    def __init__(self,a):
        self.a=a
    def __lt__(self,other):
        if(self.a<other.a):
            return"ob1 is less then ob2"
        else:
            return"ob2 is less then ob1"
    def __eq__(self,other):
        if(self.a == other.a):
            return"botyh ere equal"
        else:
            return"not equal"
ob1=a(2)
ob2=a(3)
print("passed value:",ob1 < ob2)
print(ob1 < ob2)
ob3=a(5)
ob4=a(5)
print("passed values:",ob3.a,ob4.a)
print(ob3 == ob4)
        