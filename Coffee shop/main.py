class Coffee: 
    def __init__(self,name,price):
        
        self.name = name
        self.price = price
        
class Order:
    def __init__(self):
        self.items = []
        
        
    def add_items(self, coffee):
        
        self.items.append(coffee)
        print(f"Added {coffee.name} to your order.")
        
        
    def total(self):
        return sum(item.price for item in self.items)
    
    def show_order(self):
        
        if not self.items:
            
            print("No items in order.")
            return
        print("\nYour Order:")
        
        for i, item in enumerate(self.items, 1):
            print(f"{i}.{item.name} -> ₹{item.price}") #i is the index no. for the items
            
        print(f"Total: ₹{self.total()}\n")
        
        
    def checkout(self):
        if not self.items:
            
            print("Your cart is empty.")
            
            return
        self.show_order()
        confirm = input("Proceed to checkout? (yes/no): ").strip().lower()
        
        if confirm == 'yes':
            
            print("Order confirmed! Thank you.")
            self.items.clear()
            
        else:
            print("Checkout cancelled.")
            
            
            
def main():
    
    menu = [ 
            Coffee("Espresso",250),
            Coffee("Latte",350),
            Coffee("Cappuccino",350),
            Coffee("Americano",250),
            Coffee("Macchiato",300),
            Coffee("Iced coffee",200),
            Coffee("Frappuccino",500),
            Coffee("Turkish coffee",350),
            Coffee("Affogato",450),
            Coffee("Hazelnut coffee",400),
            Coffee("Decaf coffee",250)
            
        ]
    
    order = Order()
    
    print("\n--- Coffee Menu ---")
        
    for i , coffee in enumerate(menu, 1):
            
        print(f"{i}.{coffee.name} -> ₹{coffee.price}")
            
    print("12. View Order")
    print("13. Checkout")
    print("14. Exit")
        
    while True:
        choice = input("Choose an option: ")
        
        
        if choice in ['1','2','3','4','5','6','7','8','9','10','11']:
            
            order.add_items(menu[int(choice) -1])
            
            
        elif choice == '12':
            
            order.show_order()
            
        elif choice =='13':
            
            order.checkout()
            
        elif choice =='14':
            if order.items:
                print("Sir you are going without checking out 😠.Please pay otherwise we have to call 📞911.....")
                say = input("You 👉 ").strip().lower()
                if "sorry" not in say:
                    print("911")
                else:
                    print("thanku")
                # if say != "sorry":
                #     print(" Calling 📞911....")
                # else:
                #     print("Thanks for paying.🙂")
                    
            else:
                print("Thanks for visiting. Goodbye!😊")
                rating = float(input("Can u please give a rating(0-10)?🥺..."))
                if (rating >= 5.6):
                    print("Thank u sir, have a nice day ahead!!🙂")
                    
                else:
                    print("Sorry sir for our inconvenience, we will try our best next time 😥")
                
            break
        
                
            
        else:
            
            print("Invalid choice. Try again.")
            
if __name__ == "__main__":
    
    main()
    
    