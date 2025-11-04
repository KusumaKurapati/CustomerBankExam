
class SavingsAccount:

    def __init__(self,name,balance,pin):

        self.name=name
        self.__balance=balance
        self.__pin=pin
        self.__AccountActive=True
        self.__DailyWithdrawLimit=50000
        self.__Atmcard=True
        self.__ChequeBook=True


    def __checkbal(self,epin):

        return epin==self.__pin
    

    def __UpdateDeposit(self,eamount):

        if eamount>0:

            self.__balance+=eamount


        else:

            print("Inavlid amount")


    def __UpdateWithdraw(self,eamount):

        if eamount<=self.__balance:

            if eamount<=self.__DailyWithdrawLimit:

                  self.__balance-=eamount

                  print(f"{eamount} is withdrawn successfully.remaining balance is {self.__balance}")

        else:

            print("insufficient funds")



    def __CheckAtm(self):

        if  self.__Atmcard==True:

            print("already requested")

        else:

            self.__Atmcard=True


    def __ChequeBookRequest(self):

        if self.__ChequeBook==True:

            print("already requested")

        else:

            self.__ChequeBook=True



    def __FreezeAccountCheck(self):

        if self.__AccountActive==True:

            self.__AccountActive=False

        else:

            print("account already frozen")



    def __UnfreezeAccountCheck(self):

        if self.__AccountActive==False:

            self.__AccountActive=True

        else:

            print("account already active")


    def checkbalance(self,epin):

        if self.__checkbal(epin):

            if self.__AccountActive==True:

                print("your current balance is",self.__balance)

            else:

                print("your account is inactive")

        else:

            print("incorrect pin")



    def deposit(self,epin,eamount):

        if  self.__checkbal(epin):

            self.__UpdateDeposit(eamount)



    def withdraw(self,epin,eamount):

        if self.__checkbal(epin):

            if self.__AccountActive==True:

                self.__UpdateWithdraw(eamount)


    def RequestForAtm(self):

         self.__CheckAtm()

    
    def RequestForCheckBook(self):

        self.__ChequeBookRequest()

    
    def FreezeAccount(self):

        self.__FreezeAccountCheck()


    def UnfreezeAccount(self):

        self.__UnfreezeAccountCheck()

    

class BusinessAccount(SavingsAccount):


        def __init__(self, name, balance, pin):

            super().__init__(name, balance, pin)

            self.__loanlimit=500000


        def ___loanCheck(self,lamount):

            if lamount<=self.__loanlimit:

                print("loan approved")

            else:

                print("lamount is exceeded")


        def checkbalance(self, epin):
                   
                super().__checkbal(epin)


        def RequestForLoan(self,lamount):

              self.___loanCheck(lamount)


        def ChequeBoobReq(self):

            super().____ChequeBookRequest()



        def Bwithdraw(self,eamount):

            super().____UpdateWithdraw(eamount)


b=BusinessAccount('kusuma',5000,123)
b.checkbalance(123)
b.deposit(123,50000)
b.Bwithdraw(50000)

           



             
             






    



    


















