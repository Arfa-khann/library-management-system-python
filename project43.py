import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="library_db"
)

cursor = db.cursor()
class LibraryDatabase:

    def __init__(self):
        self.db = db
        self.cursor = cursor
    # ======================== Books ==========================
    def add_book(self):
            
            
            while True:

                book_id=input("Enter Book ID: ").strip()
                if book_id == "":
                    print("❌ Book ID cannot be empty.")
                    continue
                      
                self.cursor.execute("SELECT * FROM books  WHERE book_id = %s ",(book_id,))
                book=self.cursor.fetchone()
                if book  is not None:
                    print("❌ Book ID already exists.")
                    continue
                           
                else:
                    break
            while True:

                title=input("Enter Book Title: ").strip().title()
                if title == "":
                    print("❌ Title Cannot Be Empty.")
                    continue
                else:
                    break
            while True:       
                author=input("Enter Author Name: ").strip().title()
                if author == "":
                    print("❌ Author Cannot Be Empty")
                    continue
                else:
                    break
            while True:
                category=input("Enter Category: ").strip().title()
                if category == "":
                    print("❌ Category cannot be empty.")
                    continue
                else:
                    break
            while True:
                try:
                    total_copies = int(input("Enter Total Copies: "))
            
                    if total_copies <= 0:
                        print("❌ Copies must be greater than 0.")
                        continue
                    else:
                        break
            
                except ValueError:
                    print("❌ Please enter a valid number.")

            available_copies = total_copies

            self.cursor.execute("""INSERT INTO books 
            (book_id,title,author,category,total_copies,available_copies)
            VALUES(%s,%s,%s,%s,%s,%s)
            """,(book_id,title,author,category,total_copies,available_copies,))

            self.db.commit()
            print("✅ Book Added Successfully! 📚")

    def show_books(self):
        self.cursor.execute("SELECT * FROM books")
        books=self.cursor.fetchall()
        for book in books:
          
            print("=" * 80)
            print(f"📚 BOOK DETAILS")
            print("=" * 80)
            print(f"📖 Book ID:     {book[0]}")
            print(f"📕 Title:       {book[1]}")
            print(f"✍️ Author:      {book[2]}")
            print(f"📂 Category:    {book[3]}")
            print(f"📊 Total Copies: {book[4]}")
            print(f"✅ Available:   {book[5]}")
            print("=" * 80)

    def search_book(self):
        print("\n" + "🔍 SEARCHING BOOK ID...".center(50))
        book_id=input("Enter Book ID: ")

        self.cursor.execute("SELECT * FROM books WHERE book_id = %s",(book_id,))
        book=self.cursor.fetchone()

        if book is None:
            print("❌ Book  not found!")

        else:
            print(f"✅ Book Found! 📚")
            print(f"📖 ID:     {book[0]}")
            print(f"📕 Title:  {book[1]}")
            print(f"✍️ Author: {book[2]}")
            print(f"📂 Cat:    {book[3]}")
            print(f"📊 Total:  {book[4]}")
            print(f"✅ Avail:  {book[5]}")
            print("-" * 50)

    def update_book(self):
        print("📝 UPDATE BOOK".center(60))
        while True:

            book_id=input("Enter Book ID: ")
            if book_id == "":
                print("❌ Book ID cannot be empty.")
                continue
            else:
                break
        
        self.cursor.execute("SELECT * FROM books WHERE book_id = %s",(book_id,))
        book=self.cursor.fetchone()
        
        if book is None:
            print("❌ Book  not found!")

        else:
            while True:
            
                title=input("Enter Book Title: ").strip().title()
                if title == "":
                    print("❌ Title Cannot Be Empty.")
                    continue
                else:
                    break
            while True:       
                author=input("Enter Author Name: ").strip().title()
                if author == "":
                    print("❌ Author Cannot Be Empty")
                    continue
                else:
                    break
            while True:
                category=input("Enter Category: ").strip().title()
                if category == "":
                    print("❌ Category cannot be empty.")
                    continue
                else:
                    break
            while True:
                    try:
                        total_copies = int(input("Enter Total Copies: "))
                        
                        if total_copies <= 0:
                            print("❌ Copies must be greater than 0.")
                            continue
                        else:
                            break
                        
                    except ValueError:
                        print("❌ Please enter a valid number.")
            
            available_copies = total_copies
            self.cursor.execute("""UPDATE books
                                SET title = %s,
                                author = %s,
                                category = %s,
                                total_copies = %s,
                                available_copies = %s
                                WHERE book_id = %s """,
                                (title,author,category,total_copies,available_copies,book_id,))
            self.db.commit()
            print("✅ Book Updated Successfully")

    def delete_book(self):
        while True:
            book_id=input("Enter Book ID: ")
            if book_id == "":
                print("❌ Book ID cannot be empty.")
                continue
            else:
                break
                
        self.cursor.execute("SELECT * FROM books WHERE book_id = %s",(book_id,))
        book=self.cursor.fetchone()
                
        if book is None:
            print("❌ Book  not found!")

        else:
            self.cursor.execute("DELETE FROM books  WHERE book_id = %s ",(book_id,))
            self.db.commit()
            print("✅ Book Deleted Successfully")
    # ======================== Members ==========================
    def add_member(self):
        while True:
            member_id=input("Enter Member ID: ")
            if member_id == "":
                print("❌ Member ID cannot be empty.")
                continue
                                  
            self.cursor.execute("SELECT * FROM members  WHERE member_id = %s ",(member_id,))
            existing_member=self.cursor.fetchone()
            if existing_member  is not None:
                print("❌ Member ID already exists.")
                continue
                                       
            else:
                break

        while True:
            name=input("Enter Member Name: ").strip().title()
            if name == "":
                print("❌ Name cannot be empty.")
                continue
            if not name.replace(" ", "").isalpha():
                print("❌ Name must contain only letters.")
                continue
            break
        while True:
            try:
                age = int(input("Enter Member Age: "))
                if age <= 0:
                    print("❌ Invalid Age")
                else:
                    break
            except ValueError:
                        print("❌ Enter numbers only.")
        self.cursor.execute("""INSERT INTO members
                            (member_id, name, age)
                            VALUES(%s, %s, %s)""",
                            (member_id,name,age))
        
        self.db.commit()
        print("✅ Member added successfully!")

    def show_members(self):
        self.cursor.execute("SELECT * FROM members")
        members=self.cursor.fetchall()
        print("\n               👥 ALL MEMBERS".center(60))
        print()
        print("=" * 60)
        print(f"{'Member ID':<15}{'Name':<25}{'Age':<10}")
        print("=" * 60)

        for member in members:
            print(f"{member[0]:<15}{member[1]:<25}{member[2]:<10}")

            print("=" * 60)
    def search_member(self):
        print("\n" + "🔍 SEARCHING Member ID...".center(50))
        member_id=input("Enter Member ID: ").strip()

        self.cursor.execute("SELECT * FROM members WHERE member_id = %s",(member_id,))
        existing_member_id=self.cursor.fetchone()

        if existing_member_id is None:
            print("❌ Member ID  Not Found!")

        else:
            
            print("\n               👥  MEMBERS ID FOUND ".center(60))
            print()
            print("=" * 60)
            print(f"{'Member ID':<15}{'Name':<25}{'Age':<10}")
            print("=" * 60)

            print(f"{existing_member_id[0]:<15}{existing_member_id[1]:<25}{existing_member_id[2]:<10}")

    def update_member(self):
        print("\n" + "👥 UPDATE MEMBER ID...".center(50))
        print()
        member_id=input("Enter Member ID: ").strip()
        self.cursor.execute("SELECT * FROM members WHERE member_id = %s",(member_id,))
        existing_member_id=self.cursor.fetchone()
        if existing_member_id is None:
            print("❌ Member ID  Not Found!")
        else:
            while True:
                name=input("Enter Member Name: ").strip().title()
                if name == "":
                    print("❌ Name cannot be empty.")
                    continue
                if not name.replace(" ", "").isalpha():
                    print("❌ Name must contain only letters.")
                    continue
                
                break
            while True:
                try:
                    age = int(input("Enter Member Age: "))
                    if age <= 0:
                        print("❌ Invalid Age")
                    else:
                        break
                except ValueError:
                    print("❌ Enter numbers only.")
            
            self.cursor.execute(""" UPDATE members
                                SET name = %s,
                                age = %s
                                WHERE member_id = %s""",(name,age,member_id,)) 
            self.db.commit()
            print("✅ Member Update successfully!")

    def delete_member(self):
        print("\n" + "👥 DELETE MEMBER ID...".center(50))
        print()

        member_id=input("Enter Member ID: ")

        self.cursor.execute("SELECT * FROM members WHERE member_id = %s",(member_id,))

        existing_member_id=self.cursor.fetchone()

        if existing_member_id is None:
            print("❌ Member ID  Not Found!")

        else:
            self.cursor.execute("DELETE  FROM members WHERE member_id = %s", (member_id,))

            self.db.commit()
            print("✅ Member Delete successfully!")
  # ======================== Transactions ==========================
    def issue_book(self):
        print("\n" + "📚 ISSUE BOOK".center(50))
        print()

        while True:
            member_id=input("Enter Member ID: ").strip()
            if member_id == "":
                print("❌ Member ID cannot be empty.")
                continue

            self.cursor.execute("SELECT * FROM members  WHERE member_id = %s ",(member_id,))
            existing_member=self.cursor.fetchone()
            if existing_member  is not None:
               break
                                                   
            else:
                print("❌ Member Not Found")
                
        while True:
        
            book_id=input("Enter Book ID: ").strip()
            if book_id == "":
                print("❌ Book ID cannot be empty.")
                continue
                              
            self.cursor.execute("SELECT * FROM books  WHERE book_id = %s ",(book_id,))
            book=self.cursor.fetchone()
            if book  is not None:
                break
                               
            else:
                print("❌ Book Not Found")

        self.cursor.execute("SELECT * FROM books WHERE book_id = %s",(book_id,))
        book=self.cursor.fetchone()
        if book[5] == 0:
            print("❌ No Copies Available")
        else:
            self.cursor.execute(""" INSERT INTO issues
                            (member_id, book_id, issue_date)
                            VALUES (%s, %s, CURDATE())""",(member_id,book_id,))
            self.cursor.execute("""UPDATE books
                                SET available_copies = available_copies - 1 
                                WHERE book_id = %s  """,(book_id,))

        
        self.db.commit()
        print("✅ Book Issued Successfully")

    def return_book(self):
        print("\n" + "📚 RETURN BOOK".center(50))
        print()

        # Member Check
        while True:
            member_id = input("Enter Member ID: ").strip()

            if member_id == "":
                print("❌ Member ID cannot be empty.")
                continue

            self.cursor.execute("SELECT * FROM members WHERE member_id = %s",(member_id,))

            member = self.cursor.fetchone()

            if member is None:
                print("❌ Member Not Found.")
                continue
            else:
                break

          # Book Check
        while True:
            book_id = input("Enter Book ID: ").strip()

            if book_id == "":
                print("❌ Book ID cannot be empty.")
                continue

            self.cursor.execute("SELECT * FROM books WHERE book_id = %s",(book_id,))

            book = self.cursor.fetchone()

            if book is None:
                print("❌ Book Not Found.")
                continue
            else:
                break

            # Check if book is actually issued
        self.cursor.execute("""SELECT * FROM issuesWHERE member_id = %sAND book_id = %sAND 
                            return_date IS NULL""", (member_id, book_id))

        issue = self.cursor.fetchone()
        if issue is None:
            print("❌ This book was not issued to this member.")
            return

         # Update return date
        self.cursor.execute("""UPDATE issuesSET return_date = CURDATE()WHERE issue_id = %s""", (issue[0],))

         # Increase available copies
        self.cursor.execute(""" UPDATE books SET available_copies = available_copies + 1WHERE book_id = %s""", (book_id,))

        self.db.commit()

        print("✅ Book Returned Successfully")
    def show_issued_books(self):
        print("\n" + "📚 ISSUED BOOKS".center(60))
        print()
        self.cursor.execute("""SELECT
                            issues.issue_id,
                            members.name,
                            books.title,
                            issues.issue_date,
                            issues.return_date
                        FROM issues
                        INNER JOIN members
                        ON issues.member_id = members.member_id
                        INNER JOIN books
                        ON issues.book_id = books.book_id """)
           
        issued_books = self.cursor.fetchall()

        if not issued_books:
            print("❌ No Books Issued Yet.")

        else:
            print("=" * 80)
            print(f"{'Issue ID':<10}{'Member Name':<20}{'Book Title':<20}{'Issue Date':<15}{'Return'}")
            print("=" * 80)

            for book in issued_books:

                return_status = "Pending" if book[4] is None else book[4]

            print(
                f"{book[0]:<10}"
                f"{book[1]:<20}"
                f"{book[2]:<20}"
                f"{str(book[3]):<15}"
                f"{return_status}")

            print("=" * 80)
    def member_history(self):
        while True:
            member_id = input("Enter Member ID: ").strip()
        
            if member_id == "":
                print("❌ Member ID cannot be empty.")
                continue
            self.cursor.execute("SELECT * FROM members WHERE member_id = %s",(member_id,))
            member = self.cursor.fetchone()
            if member is None:
                print("❌ Member Not Found.")
                continue
            else:
                self.cursor.execute("""SELECT
                                    issues.issue_id,
                                    members.name,
                                    books.title,
                                    issues.issue_date,
                                    issues.return_date
                                    FROM issues
                                    INNER JOIN members
                                    ON issues.member_id = members.member_id
                                    INNER JOIN books
                                    ON issues.book_id = books.book_id 
                                    WHERE issues.member_id = %s""",(member_id,))
                           
                issued_books = self.cursor.fetchall()
                if not issued_books:
                    print("❌ This member has not issued any books yet.")
                else:
                    print("\n" + "👤 MEMBER HISTORY".center(70))
                    print(f"\nMember Name : {issued_books[0][1]}")
                    print("=" * 70)
                    print(f"{'Issue ID':<10}{'Book Title':<25}{'Issue Date':<15}{'Return Status'}")
                    print("=" * 70)

                    for book in issued_books:

                        return_status = "Pending" if book[4] is None else str(book[4])

                    print(
                        f"{book[0]:<10}"
                        f"{book[2]:<25}"
                        f"{str(book[3]):<15}"
                        f"{return_status}")

                    print("=" * 70)
                    break

    def dashboard(self):
        self.cursor.execute("SELECT COUNT(book_id) FROM books")
        total_books = self.cursor.fetchone()[0]
    
   
        self.cursor.execute("SELECT COUNT(member_id) FROM members")
        total_members = self.cursor.fetchone()[0]
     
    
        self.cursor.execute("SELECT COUNT(issue_id) FROM issues")
        total_issued = self.cursor.fetchone()[0]
    

        self.cursor.execute("SELECT SUM(available_copies) FROM books")
        available_books = self.cursor.fetchone()[0]
   

        self.cursor.execute("SELECT COUNT(book_id)FROM issues WHERE return_date IS NULL")
        pending_returns = self.cursor.fetchone()[0]

        print("=" * 45)
        print("📊 LIBRARY DASHBOARD".center(45))
        print("=" * 45)

        print(f"📚 Total Books       : {total_books}")
        print(f"👤 Total Members     : {total_members}")
        print(f"📖 Books Issued      : {total_issued}")
        print(f"✅ Available Copies  : {available_books}")
        print(f"⏳ Pending Returns   : {pending_returns}")

        print("=" * 45)
    
    def login(self):
        print("""
    ╔══════════════════════════════════════════════════════╗
    ║                                                      ║
    ║    📚   WELCOME TO LIBRARY SYSTEM   📚              ║
    ║                                                      ║
    ║    ┌──────────────────────────────────────────┐      ║
    ║    │  📖  Read. Learn. Grow.                │      ║
    ║    │  ✨  Knowledge is Power                │      ║
    ║    └──────────────────────────────────────────┘      ║
    ║                                                      ║
    ║    👤 Please Login to continue...                   ║
    ║                                                      ║
    ╚══════════════════════════════════════════════════════╝
    """)

        admin_username = "admin"
        admin_password = "12345"
        while True:

                username = input("👤 Username: ").strip()
                if username == "":
                    print("❌ Username cannot be empty.")
                    continue
                
                break
        while True:
            password = input("🔑 Password: ").strip()

            if password == "":
                print("❌ Password cannot be empty.")
                continue

            break
        if username == admin_username and password == admin_password:
            
            print("✅ Login Successful")
            self.show_menu()
        else:
            print("❌ Invalid Username or Password")

    def show_menu(self):
        while True:
        
            print("=" * 45)
            print("=======================================")
            print("📚 LIBRARY MANAGEMENT SYSTEM".center(45))
            print("=======================================")
            print("=" * 45)

            print("📚 BOOKS")
            print("1. Add Book")
            print("2. Show Books")
            print("3. Search Book")
            print("4. Update Book")
            print("5.  Delete Book")

            print("👤 MEMBERS")
            print("66.  Add Member")
            print("7.   Show Members")
            print("8.   Search Member")
            print("9.   Update Member")
            print("10.  Delete Member")

            print("📖 TRANSACTIONS")
            print("11.Issue Book ")
            print("12. Return Book")
            print("13. Show Issued Books")
            print("14. Member History")
            print("📊 REPORTS")
            print("15.  Dashboard")
            print("0. Exit")


            while True:
                choice = input("Enter Your Choice: ")
                if choice == "":
                    print("❌ Choice cannot be empty.")
                    continue
                break
            if choice == "1":
                book.add_book()

            elif choice == "2":
                book.show_books()

            elif choice == "3":
                book.search_book()

            elif choice == "4":
                book.update_book()
            elif choice == "5":
                book.delete_book()

            elif choice == "6":
                book.add_member()

            elif choice == "7":
                book.show_members()

            elif choice == "8":
                book.search_member()

            elif choice == "9":
                book.update_member()

            elif choice == "10":
                book.delete_member()
            elif choice == "11":
                book.issue_book()
                    
            elif choice == "12":
                book.return_book()
            
            elif choice == "13":
                book.show_issued_books()

            elif choice == "14":
                book.member_history()

            elif choice == "15":
               book.dashboard()

            elif choice == "0":
                print("Thank You!")
                break

            else: 
                print("INVALID CHOICE!")


                 
book=LibraryDatabase()
book.login()







