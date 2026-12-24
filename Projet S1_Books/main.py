from data import *
from management import *
from display import *


def display_menu():
    print("\n========== LIBRARY MANAGEMENT MENU ==========")
    print("1. Add a new book")
    print("2. Delete a book")
    print("3. Search and display a book")
    print("4. Display the book with maximum copies")
    print("5. Display all books")
    print("6. Display the author with the highest number of books")
    print("0. Exit")
    print("==============================================")


def read_book(): # fct khassa b tssjal dial lktoba
    while True:
        isbn = input("ISBN : ").strip()
        if isbn:
            break
        print("L'ISBN ne peut pas etre vide.")

    title = input("Title : ").strip()
    author = input("Author : ").strip()

    while True:
        copies = input("Copies : ").strip()
        if copies.isdigit() and int(copies) > 0:
            break
        print("Le nombre d'exemplaires doit etre un entier positif.")

    return {
        "isbn": isbn,
        "title": title,
        "author": author,
        "copies": int(copies),
    }


def main():
    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        match choice:
            case "1":
                add_book(read_book())
            case "2":
                isbn = input("ISBN du livre a supprimer : ").strip()
                delete_book(isbn)
            case "3":
                isbn = input("ISBN du livre a rechercher : ").strip()
                search_book(isbn)
            case "4":
                display_max_copies()
            case "5":
                display_books()
            case "6":
                display_top_author()
            case "0":
                print("Bye ؛)")
                break
            case _:
                print("Choix invalide, saisir un nombre entre 0 et 6.")

main()