class Publisher:
    def __init__(self):
        self.pid = input("Enter publisher ID: ")
        self.pname = input("Enter publisher name: ")

    def display(self):
        print("Publisher ID:", self.pid)
        print("Publisher Name:", self.pname)


class Book(Publisher):
    def __init__(self):
        super().__init__()
        self.title = input("Enter book title: ")
        self.author = input("Enter author: ")

    def display(self):
        super().display()
        print("Title:", self.title)
        print("Author:", self.author)


class Python(Book):
    def __init__(self):
        super().__init__()
        self.price = float(input("Enter price: "))
        self.pages = int(input("Enter number of pages: "))

    def display(self):
        super().display()
        print("Price:", self.price)
        print("Pages:", self.pages)


p = Python()
p.display()

