from pathlib import Path
import os
import streamlit as st

st.title("File Management System")

# ---------------- FILE FUNCTIONS ---------------- #

def readfileandfolder():
    p = Path('')
    items = list(p.rglob('*'))

    if items:
        st.subheader("Files and Folders")
        for index, file in enumerate(items):
            st.write(f"{index + 1} - {file}")
    else:
        st.info("No files or folders found")


def create_file(file_name, content):
    p = Path(file_name)

    if p.exists():
        st.warning("FILE ALREADY EXISTS!")
    else:
        with open(file_name, 'w') as file:
            file.write(content)
        st.success("FILE CREATED!")


def read_file(file_name):
    p = Path(file_name)

    if p.exists():
        with open(file_name, 'r') as file:
            data = file.read()

        st.text_area("File Content", data, height=200)
    else:
        st.error("FILE NOT FOUND!")


def update_file(file_name, content, mode):
    p = Path(file_name)

    if p.exists():

        if mode == "Overwrite":
            with open(file_name, 'w') as file:
                file.write(content)

        elif mode == "Append":
            with open(file_name, 'a') as file:
                file.write(content)

        st.success("FILE UPDATED!")

    else:
        st.error("FILE DOES NOT EXIST!")


def delete_file(file_name):
    p = Path(file_name)

    if p.exists():
        os.remove(p)
        st.success("FILE DELETED!")
    else:
        st.error("FILE DOES NOT EXIST!")


def rename_file(old_name, new_name):
    p = Path(old_name)

    if p.exists():
        p.rename(new_name)
        st.success("FILE RENAMED!")
    else:
        st.error("FILE NOT FOUND!")


def create_folder(folder_name):
    p = Path(folder_name)

    if p.exists():
        st.warning("FOLDER ALREADY EXISTS!")
    else:
        p.mkdir()
        st.success("FOLDER CREATED!")


def delete_folder(folder_name):
    p = Path(folder_name)

    if p.exists():
        p.rmdir()
        st.success("FOLDER DELETED!")
    else:
        st.error("FOLDER NOT FOUND!")


# ---------------- UI ---------------- #

menu = st.sidebar.selectbox(
    "Select Operation",
    [
        "Show Files/Folders",
        "Create File",
        "Read File",
        "Update File",
        "Delete File",
        "Rename File",
        "Create Folder",
        "Delete Folder"
    ]
)

if menu == "Show Files/Folders":
    readfileandfolder()

elif menu == "Create File":
    file_name = st.text_input("Enter File Name")
    content = st.text_area("Enter File Content")

    if st.button("Create File"):
        create_file(file_name, content)

elif menu == "Read File":
    file_name = st.text_input("Enter File Name")

    if st.button("Read File"):
        read_file(file_name)

elif menu == "Update File":
    file_name = st.text_input("Enter File Name")
    content = st.text_area("Enter New Content")

    mode = st.radio("Select Update Mode", ["Overwrite", "Append"])

    if st.button("Update File"):
        update_file(file_name, content, mode)

elif menu == "Delete File":
    file_name = st.text_input("Enter File Name")

    if st.button("Delete File"):
        delete_file(file_name)

elif menu == "Rename File":
    old_name = st.text_input("Old File Name")
    new_name = st.text_input("New File Name")

    if st.button("Rename File"):
        rename_file(old_name, new_name)

elif menu == "Create Folder":
    folder_name = st.text_input("Enter Folder Name")

    if st.button("Create Folder"):
        create_folder(folder_name)

elif menu == "Delete Folder":
    folder_name = st.text_input("Enter Folder Name")

    if st.button("Delete Folder"):
        delete_folder(folder_name)