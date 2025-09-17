from db import sb

def top_borrowed_books():
    query = """
    SELECT b.title, COUNT(r.book_id) as borrow_count
    FROM borrow_records r
    JOIN books b ON r.book_id = b.book_id
    GROUP BY b.title
    ORDER BY borrow_count DESC
    LIMIT 5;
    """
    return sb.rpc("exec_sql", {"sql": query}).execute().data  # needs a function in Supabase

def overdue_books():
    query = """
    SELECT m.name, b.title, r.borrow_date
    FROM borrow_records r
    JOIN members m ON r.member_id = m.member_id
    JOIN books b ON r.book_id = b.book_id
    WHERE r.return_date IS NULL AND r.borrow_date < NOW() - interval '14 days';
    """
    return sb.rpc("exec_sql", {"sql": query}).execute().data

def books_per_member():
    query = """
    SELECT m.name, COUNT(r.book_id) as total_borrowed
    FROM members m
    LEFT JOIN borrow_records r ON m.member_id = r.member_id
    GROUP BY m.name;
    """
    return sb.rpc("exec_sql", {"sql": query}).execute().data
