from db import sb
def delete_member(member_id):
    borrowed = sb.table("borrow_records").select("*").eq("member_id", member_id).is_("return_date", None).execute()
    if borrowed.data:
        return {"error": "Member has borrowed books, cannot delete"}
    return sb.table("members").delete().eq("member_id", member_id).execute().data
def delete_book(book_id):
    borrowed = sb.table("borrow_records").select("*").eq("book_id", book_id).is_("return_date", None).execute()
    if borrowed.data:
        return {"error": "Book currently borrowed, cannot delete"}
    return sb.table("books").delete().eq("book_id", book_id).execute().data