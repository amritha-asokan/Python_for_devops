# This program lists the files in the specified folders. The user is prompted to enter folder names separated by commas. The program then attempts to list the files in each folder and handles the case where a folder is not found.
import os

def list_files_in_folders(folder_name):
        try:
           filenames=os.listdir(folder_name)
           return filenames, None
        except FileNotFoundError:
           return None,"Folder not found"
    
def main():
    folder_names=input("Enter folder names separated by commas: ").split(",")
    for folder in folder_names:
        listfiles,error=list_files_in_folders(folder)
        #listfiles will be None if the folder is not found, otherwise it will contain the list of files in the folder
        if listfiles is not None:
           print(f"Files in folder '{folder}':")
           for file in listfiles:
              print(file)
        else: 
           print(f"Folder :'{folder}', Error: {error}")
if __name__ == "__main__":
    main()