import sqlite3 as sql

con=sql.connect("mecadineobadb.db")
cur=con.cursor()

con.execute("CREATE TABLE IF NOT EXISTS sagnebi (sagnebi_ID INTEGER PRIMARY KEY AUTOINCREMENT, sagnani TEXT)")
con.execute("CREATE TABLE IF NOT EXISTS cxrili (cxrili_ID INTEGER PRIMARY KEY AUTOINCREMENT, sagani_ID INTEGER,maswavlebeli TEXT, dge TEXT,saati TEXT)")

def add_sagani():
    sagani=input("sheikvanet dasamtebeli sagani: ")
    con.execute("INSERT INTO sagnebi (sagnani) VALUES (?)", (sagani,))
    print("sagani warmatebit daemata - _ -")
    con.commit()


def update_sagani():
    sag_ID=int(input("sheikvanet shesacvleli sagnis ID: "))
    up_sagani=input("sheikvanet sagnis axali mnishvneloba: ")
    con.execute("UPDATE sagnebi SET sagnani=? WHERE sagnebi_ID=?",(up_sagani,sag_ID))
    con.commit()
    print("sahani warmatebit sheicvala")


def delete_sagani():
    sag_ID=int(input("sheikvanet wasashleli sagnis ID: "))
    con.execute("DELETE FROM sagnebi WHERE sagnebi_ID=?",(sag_ID,))
    con.execute("DELETE FROM cxrili WHERE sagani_ID=?",(sag_ID,))
    con.commit()
    print("monacemi warmatebit waishala")

def show_sagnebi():
    cur.execute("SELECT * FROM sagnebi")
    sagnebi=cur.fetchall()

    for sagani in sagnebi:
        print(f"sagani_ID: {sagani[0]} | sagani: {sagani[1]}")


# show_sagnebi()

def add_cxrili():
    sagani_id=int(input("sheikvanet sagnis id: "))
    masw=input("sheikvanet sagnis maswavlebeli: ")
    dge=input("sheikvanet sagnis dge: ")
    dro=input("sheikvanet chatarebis saati: ")
    con.execute("INSERT INTO cxrili (sagani_ID, maswavlebeli,dge,saati) VALUES (?,?,?,?)",(sagani_id,masw,dge,dro))
    con.commit()

def delete_cxrili():
    cxrili_ID=int(input("sheikvanet wasashleli cxrilis ID: "))
    con.execute("DELETE FROM cxrili WHERE cxrili_ID=?",(cxrili_ID,))
    con.commit()

def get_all_info():
    cur.execute("SELECT sagnebi.sagnani,cxrili.maswavlebeli,cxrili.saati,cxrili.dge FROM sagnebi inner join cxrili on sagnebi.sagnebi_ID=cxrili.sagani_ID")

    data=cur.fetchall()

    for i in data:
        print(f"sagani: {i[0]} | maswavlebeli: {i[1]} | dro: {i[2]} | dge: {i[3]} ")



while True:
    print("sheikvanet romeli operaciis ganxorcieleba gsurt \n" \
    "1 sagnis damateba \n" \
    "2 sagnis ganaxleba \n"
    "3 sagnis washla \n"
    "4 sagnebis chveneba \n"
    "5 cxrilshi elementebis damateba \n"
    "6 cxrilshi washla \n"
    "7 yvela infos chveneb")

    ind=int(input( "sheikvanet shesabamisi ricxvi: "))

    if ind==1:
        add_sagani()
    elif ind==2:
        update_sagani()
    elif ind==3:
        delete_sagani()
    elif ind==4:
        show_sagnebi()
    elif ind==5:
        add_cxrili()
    elif ind==6:
        delete_cxrili()
    elif ind==7:
        get_all_info()
    else:
        print("araswori ricxvi")
