from db_connection import get_connection

def add_students(name,age,gender,department,email,phone):

    conn=get_connection()
    cursor=conn.cursor()

    sql="""
    insert into students
    (name,age,gender,department,email,phone)
    values(%s,%s,%s,%s,%s,%s)
    """
    values=(name,age,gender,department,email,phone)
    cursor.execute(sql, values)
    conn.commit()
    cursor.close()
    conn.close()


def view_students():
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("select * from students")
    records=cursor.fetchall()
    cursor.close()
    conn.close()

    return records

def delete_students(std_id):

    conn.get_connection()

    cursor=conn.cursor()

    cursor.execute("delete from students where std_id=%s",(std_id))
    conn.commit()
    deleted=cursor.rowcount

    cursor.close()
    conn.close()

    return deleted


def update_students(std_id,name,age,gender,department,email,phone):
    conn=get_connection()
    cursor=conn.cursor()

    sql="""

    update students set name=%s,age=%s,gender=%s,department=%s,email=%s,phone=%s where std_id =%s
    """
    values=(name,age,gender,department,email,phone,std_id)

    cursor.execute(sql, values)
    conn.commit()
    updated=cursor.rowcount

    cursor.close()
    conn.close()
    return updated





