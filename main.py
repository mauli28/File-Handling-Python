import os
from pathlib import Path
 
def readfileandfolder():
    path = Path('')
    items = list(path.rglob('*'))
    for i ,items in enumerate(items):
        print(f"{i+1}. {items}")


def createfile():
    try:
        readfileandfolder()
        name = input("Enter the name of the file to create: ")
        p= Path(name)
        if not p.exists():
            data = input("Enter the data for the new file: ")
            with open(p, 'w') as fs:
                fs.write(data)
            print(f"File '{name}' created successfully.") 
        else:
            print(f"File '{name}' already exists.")      
    except Exception as e:
        print(f"An error occurred: {e}")

print("press 1 for create a new file")
print("press 2 for reading a file")
print("press 3 for updating a file")
print("press 4 for deleting a file")

check=int(input("Enter your choice: "))

def readfile():
    try:
        readfileandfolder()
        name = input("Enter the name of the file to read: ")
        p= Path(name)
        if p.exists() and p.is_file():
            with open(p, 'r') as fs:
                data = fs.read()
                print(f"Contents of '{name}':\n{data}")
        else:
            print(f"File '{name}' does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")

def updatefile():
    try:
        readfileandfolder()
        name = input("Enter the name of the file to update: ")
        p= Path(name)
        if p.exists() and p.is_file():
            print(f"press 1 for changing the name of the file")
            print(f"press 2 for overwriting the file")
            print(f"press 3 for appending the file")
            choice = int(input("Enter your choice: "))
            if choice == 1:
                new_name = input("Enter the new name for the file: ")
                new_p = Path(new_name)
                if not new_p.exists():
                    p.rename(new_p)
                    print(f"File '{name}' renamed to '{new_name}' successfully.")
                else:
                    print(f"File '{new_name}' already exists.")
            elif choice == 2:
                data = input("Enter the new data for the file: ")
                with open(p, 'w') as fs:
                    fs.write(data)
                print(f"File '{name}' updated successfully.")
            elif choice == 3:
                data = input("Enter the data to append to the file: ")
                with open(p, 'a') as fs:
                    fs.write(data)
                print(f"Data appended to '{name}' successfully.")
        else:
            print(f"File '{name}' does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")
def deletefile():
    try:
        readfileandfolder()
        name = input("Enter the name of the file to delete: ")
        p= Path(name)
        if p.exists() and p.is_file():  
            os.remove(p)
            print(f"File '{name}' deleted successfully.")
        else:
            print(f"File '{name}' does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")                 
if check==1:
    createfile()
elif check==2:
    readfile()
elif check==3:
    updatefile()  
elif check==4:
    deletefile()
else:
    print("Invalid choice. Please select a valid option.")
