from db import sb
def list_books():
    return sb.table("books").select("*").execute().data
def search_books(keyword):
    return sb.table("books").select("*").ilike("title", f"%{keyword}%").execute().data
def member_details(member_id):
    member = sb.table("members").select("*").eq("member_id", member_id).execute().data
    borrowed = sb.table("borrow_records").select("*, books(title,author)").eq("member_id", member_id).is_("return_date", None).execute().data
    return {"member": member, "borrowed_books": borrowed}