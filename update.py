from db import sb
def update_book_stock(book_id, new_stock):
    return sb.table("books").update({"stock": new_stock}).eq("book_id", book_id).execute().data
def update_member_email(member_id, new_email):
    return sb.table("members").update({"email": new_email}).eq("member_id", member_id).execute().data