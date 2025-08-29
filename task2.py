# Mini Libarary Management System
# This program allows adding, displaying, borrowing and returning book records.

#---------------------------START OF PROGRAM---------------------------#
#------------------Importing Required Libraries------------------------#

import os
import json

#-------------------------Store JSON data to file----------------------#
DATA_FILE = "books.json"

#-----Load JSON data from file if exists else create an empty file-----#

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    else:
        with open(DATA_FILE, "w") as file:
            json.dump([], file)
        return []
    
#-----------------------------------------------------------------------#
#-------------------------- Data Saving Function -----------------------#

def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)    
    
#----------------------------------------------------------------------#  
#-----------------------Function to add a new book---------------------#

def add_book(books):
    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Book Author: ")
    quantity = input("Enter Quantity: ")
    
    
# Check if book_id already exists
    
    for book in books:
        if book['book_id'] == book_id:
            print("Book ID already exists. Please use a unique ID.")
            return
        
    books.append({
        "book_id": book_id,
        "title": title,
        "author": author,
        "quantity": quantity,
        "max_quantity": quantity
    })
    save_data(books)
    print("Book added successfully.")

#-----------------------------------------------------------------------#    
#---------------------Function to view all Books------------------------#

def view_books(books):
    if not books:
        print("No books available.")
    else:
        print("\nAvailable Books:")
        for book in books:
            print(f"ID: {book['book_id']}, Title: {book['title']}, Author: {book['author']}, Quantity: {book['quantity']}")
            
#-----------------------------------------------------------------------#
#-------------------Function for Borrowing Book-------------------------#

def borrow_book(books):
    book_id = input("Enter Book ID to borrow: ")
    for book in books:
        if book['book_id'] == book_id:
            if int(book['quantity']) > 0:
                book['quantity'] = str(int(book['quantity']) - 1)
                save_data(books)
                print(f"You have successfully borrowed '{book['title']}'.")
                return
            else:
                print("Sorry, this book is currently unavailable.")
                return
    
#-----------------------------------------------------------------------#
#-------------------Function for Returning Book-------------------------#

def return_book(books):
    book_id = input("Enter Book ID to return: ")
    for book in books:
        if book['book_id'] == book_id:
            if int(book['quantity']) >= int(book['max_quantity']):
                print("Cannot return this book as the library already has maximum copies.")
                return
            else:
                book['quantity'] = str(int(book['quantity']) + 1)
                save_data(books)
                print(f"You have successfully returned '{book['title']}'.")
                return
    print("Book ID not found.")

#-----------------------------------------------------------------------#
#-------------------Function for displaying the menu--------------------#

def menu():
        print("\nMenu:")
        print("1. Add Book")
        print("2. View Books")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Exit")

#-----------------------------------------------------------------------#
#-------------------Main function to run the program--------------------#

def main():
    while True:
        menu()
        choice = input("Enter Your Choice (1-5): ")
        if choice == '1':
            add_book(books=load_data())
        elif choice == '2':
            view_books(books=load_data())
        elif choice == '3':
            borrow_book(books=load_data())
        elif choice == '4':
            return_book(books=load_data())
        elif choice == '5':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")
            
#-----------------------------------------------------------------------#
#-------------------Program execution starts here-----------------------#

if __name__ == "__main__":
    main()         
    
#----------------------------END OF PROGRAM----------------------------#
#----------------------------------------------------------------------#   