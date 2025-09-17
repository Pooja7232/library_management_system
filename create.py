from db import sb
def add_member(name, email):
    return sb.table("members").insert({"name": name, "email": email}).execute().data
def add_book(title, author, category, stock):
    return sb.table("books").insert({
        "title": title, "author": author,
        "category": category, "stock": stock
    }).execute().data