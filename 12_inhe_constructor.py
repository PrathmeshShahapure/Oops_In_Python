class Phone():

    def __init__(self,phone,price,model):
        self.phone=phone
        self.__price=price
        self.model=model


class Smartphone(Phone):
    pass

s=Smartphone("Iphone",150000,17)
print(s.model)
print(s.phone)
# if child doesn't have its own constructor it will look into parent 
# and private attributes can not be accessable to child
print(s.__price)