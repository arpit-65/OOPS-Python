class Atm:

  def __init__(self):

    self.__pin = " "
    self.__balance = 0

    self.menu()

  def menu(self):
    user_input = input("""
  Hello, how would you like to proceed?
  1. Enter 1 to create pin
  2. Enter 2 to deposit
  3. Enter 3 to withdraw
  4. Enter 4 to check balance
  5. Enter 5 to exit
  """)

    if user_input == "1":
      self.create_pin()
    elif user_input == "2":
      self.deposit_money()
    elif user_input == "3":
      self.withdraw_money()
    elif user_input == "4":
      self.check_balance()
    else:
      print("bye")

  def create_pin(self):
    self.__pin = input("Enter your pin")
    print("pin set successfully")
    self.menu()

  def deposit_money(self):
    temp = input("Enter your pin: ")
    if temp == self.__pin:
      amount = int(input("Enter your deposit amount: "))
      self.__balance += amount
      print(f"Deposit successful. New balance: {self.__balance}")
    self.menu()

  def withdraw_money(self):
   temp = input("Enter your pin: ")
   if temp == self.__pin:
    amount = int(input("Enter your withdraw amount: "))
    if amount > self.__balance:
      print("Insufficient balance")
    else:
      self.__balance -= amount
      print(f"Withdrawal successful. New balance: {self.__balance}")
    self.menu()

  def check_balance(self):
    print(f"Your current balance is: {self.__balance}")
    self.menu()

sbi = Atm()
