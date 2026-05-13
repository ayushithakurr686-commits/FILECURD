#PROJECT - CRUD Operations

"""
try
except
"""


from pathlib import Path
import os #operating system
def readfileandfolder():
        try:
                p = Path('')
                items = list(p.rglob('*'))
                for index , file in enumerate(items):
                        print(f'{index+1} - {file}')
        except Exception as e:
                print(e)
        


def create_file():
        try:
                readfileandfolder()
                file_name = input('Enter name of your file:')
                p = Path(file_name)
                if p.exists():
                        print('file alrea exist')
                else:
                        with open(file_name,'w') as file:
                                content =input('Enter your file content:')
                                file.write(content)
                                print('FILE ADDED!')
        except Exception as e:
                print(e)

def read_file():
        try:
                readfileandfolder()
                file_name = input('enter name of your file:')
                p = Path(file_name)
                if p.exists():
                        with open(file_name,'r') as file:
                                print(file.read())
                else:
                        print('FILE NOT FOUND!') 

        except Exception as e:
               print(e)          

def update_file():
        try:
                readfileandfolder()
                file_name = input('enter name of your file:')
                p = Path(file_name)
                if p.exists():
                        print('Press 1 to overwrite the content')
                        print('Press 2 to append the content')
                        option = int(input('enter your choice for updating a file'))
                        if option ==1:
                                with open (file_name, 'w') as file :
                                        content = input('Enter your content')
                                        file.write(content)
                                        print('CONTEND CHANGE...')
                        
                        elif option ==2:
                                with open(file_name , 'a') as file:
                                        content = input('Enter your content')
                                        file.write(content)
                                        print('CONTEND CHANGE...')
                        else:
                                print('INVAILED INPUT')
                else:
                        print('FILE DOES NOT EXIST') 
        except Exception as e:
                print(e)
def delete_file():
        try:
                readfileandfolder()
                file_name = input('Enter name of your file:')
                p = Path(file_name)
                if p.exists():
                        os.remove(p)#os is removing path of the file completely from the system.
                        print('FILE DELETED')
                else:
                        print('FILE DOES NOT EXISTS')
        except Exception as e:
                print(e)

def rename_file():
        readfileandfolder()
        file_name = input('Enter name of your file:')
        p =Path(file_name)
        if p.exists():
                new_file = input('Enter new name of your file:')
                p.rename(new_file)
                print('FILE RENAMED!')
        else:
                print('FILE NOT FOUND!')

def create_folder():
        readfileandfolder()
        folder_name = input('Enter name of your folder :')
        p = Path(folder_name)
        if p.exists():
                print('FOLDER ALREADY EXISTS!')
        else:
                p.mkdir()
                print('FOLDER CREATED!')


def delete_folder():
        readfileandfolder()
        folder_name = input('Enter name of your folder :')
        p = Path(folder_name)
        if p.exists():
                p.mkdir()
                print('FOLDER DELETED!')
        else:
                print('FOLDER IS NOT FOUND')

def create_file_in_folder():
        folder_name = input('Enter a name of your folder')
        file_name = input('Enter a name of your file')
        p =Path(folder_name/file_name)
        if p.exists():
                print('FILE IS ALREADY EXISTS!')
        else:
                pass
        
while True:

        print("Press 1 for creating a file")
        print("Press 2 for reading a file")
        print("Press 3 for updating a file")
        print("Press 4 for deleting a file")
        print("Press 5 for renameing a file")
        print("Press 6 for creating a folder")
        print("Press 7 for deleleting a folder")
        print("Press 0 for existing...")

        option = int(input('Enter your choice:'))
        if option == 1:
                create_file()
        elif option ==2:
                read_file()
        elif option ==3:
                update_file()
        elif option ==4:
                delete_file()
        elif option ==5:
                rename_file()  
        elif option ==6:
                create_folder()
        elif option ==7:
                delete_folder()

        elif option ==0:
                break