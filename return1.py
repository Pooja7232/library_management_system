from db import sb
from datetime import datetime

def return_book(record_id):
    rec = sb.table("borrow_records").select("*").eq("record_id", record_id).execute()
    if not rec.data:
        return {"error": "Record not found"}
    if rec.data[0]["return_date"]:
        return {"error": "Already returned"}

    sb.table("borrow_records").update({"return_date": datetime.utcnow().isoformat()}).eq("record_id", record_id).execute()
    book_id = rec.data[0]["book_id"]
    book = sb.table("books").select("stock").eq("book_id", book_id).execute()
    if book.data:
        sb.table("books").update({"stock": book.data[0]["stock"] + 1}).eq("book_id", book_id).execute()
    return {"success": "Book returned"}
