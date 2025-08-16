class Bank :
  def __init__(self,name,balance):
    self.name= name
    self.balance= balance

  def deposite(self,amount):
     self.balance += amount 
     return f"{amount} is deposited & current balance is {self.balance}" 

  def withdraw(self,amount):
    if amount <= self.balance : 
      self.balance -= amount 
      return f"{amount} is withdrawn & current balance is {self.balance}" 
    else:
      return "insufficient balance "



holder1= Bank("Siddhey",10000)
print(holder1.deposite(1000))
print(holder1.withdraw(5000))

print(holder1.balance)
print(holder1.name)