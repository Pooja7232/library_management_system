from db import sb

def borrow_book(member_id, book_id):
    book = sb.table("books").select("stock").eq("book_id", book_id).execute()
    if not book.data or book.data[0]["stock"] <= 0:
        return {"error": "Book not available"}

    sb.table("books").update({"stock": book.data[0]["stock"] - 1}).eq("book_id", book_id).execute()
    return sb.table("borrow_records").insert({"member_id": member_id, "book_id": book_id}).execute().data
