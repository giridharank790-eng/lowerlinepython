import sqlite3  # Import database library
c = sqlite3.connect('student.db')  # Connect/create database file
c.execute("CREATE TABLE IF NOT EXISTS student(ID INTEGER PRIMARY KEY,Name TEXT,Age INT,Address TEXT,Salary REAL)")  # Create table with 5 columns
while True:  # Infinite menu loop
    print("\n1.Add 2.View 3.Update 4.Delete 5.Reset")  # Show menu
    ch = input("Choice: ")  # Get user choice
    if ch == '1':  # ADD: Insert new student record
        c.execute("INSERT INTO student(Name,Age,Address,Salary) VALUES(?,?,?,?)",(input("Name: "),input("Age: "),input("Address: "),input("Salary: "))); c.commit(); print("Added!")
    elif ch == '2':  # VIEW: Show all records as tuples
        [print(r) for r in c.execute("SELECT * FROM student")]    
       
    elif ch == '3':  # UPDATE: Modify by ID (blank=skip field)
        i,n,a,d,s = input("ID: "),input("Name: "),input("Age: "),input("Addr: "),input("Sal: ")  # Get ID and new values
        u = [x for x in [n and f"Name='{n}'",a and f"Age={a}",d and f"Address='{d}'",s and f"Salary={s}"] if x]  # Build non-empty updates
        c.execute(f"UPDATE student SET {','.join(u)} WHERE ID={i}") if u else 0; c.commit(); print("Updated!" if u else "No change")
        
        
    elif ch == '4':  # DELETE: Remove one record by ID
        c.execute("DELETE FROM student WHERE ID=?",(input("ID: "),)); c.commit(); print("Deleted!")
           
    elif ch == '5':  # RESET: Delete all records 
        c.execute("DELETE FROM student"); c.commit(); print("Reset!")
