class Books():
    noOfBooks=0
    def __init__(self,bkName,author):
        self.bkName=bkName
        self.author=author
        Books.noOfBooks=Books.noOfBooks+1

    def display(self):
        print(f"Book name:{self.bkName}\nAuthor:{self.author}\nNumber of books:{Books.noOfBooks}")



book1=Books("Think Like a monk","Jay shetty") #Books(book1,pm1,pm2)

book1.display()

book2=Books("Think and grow rich","Napolean hill")

book2.display()