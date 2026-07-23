import zipfile
import os
import re
import shutil



# Set the file name and paths
filename = "Grupo Energia new 7.v1i.voc"
extract_to_path = r'C:\Users\mridu\Documents\Graymatics\Downloads Office\Cleanup'
zip_file_path = os.path.join(extract_to_path, f'{filename}.zip')

regexVar = "GER2285_UFV_SCR03_AREA01_SPV01_E01_"


# Define the directory path for the annotated images
directory_path = os.path.join(extract_to_path, filename, 'train')

# Define the final zip file name
final_zip_file = f"{filename}_RENAMED.zip"




def unzip_file(zip_file_path, extract_to_path):
    """
    Unzips a zip file to a folder named after the zip file inside the specified directory.
    
    Parameters:
    zip_file_path (str): Path to the zip file.
    extract_to_path (str): Directory where the contents will be extracted.
    """
    # Get the base name of the zip file (without extension)
    folder_name = os.path.splitext(os.path.basename(zip_file_path))[0]
    # Create a full path for the new folder
    full_extract_path = os.path.join(extract_to_path, folder_name)
    
    # Create the directory if it does not exist
    if not os.path.exists(full_extract_path):
        os.makedirs(full_extract_path)
        
    # Unzip the file into the new folder
    with zipfile.ZipFile(zip_file_path, 'r') as zip_ref:
        zip_ref.extractall(full_extract_path)
        print(f"Extracted all files to {full_extract_path}")


def rename_files_in_directory(directory):
    #Edit the 'pattern' variable's first part (UFV_JAU_I_ in this case) whith whatever is the constant in your files
    pattern = re.compile(r'(' + re.escape(regexVar) + r'\d+_\d+)_jpg\.rf\.[a-f0-9]+')  
    for filename in os.listdir(directory):       
        if filename.endswith(".jpg") or filename.endswith(".xml"):
            match = pattern.search(filename)
            if match:
                original_name = match.group(1)
                if filename.endswith(".jpg"):
                    new_filename = original_name + ".jpg"
                elif filename.endswith(".xml"):
                    new_filename = original_name + ".xml"
                
                old_file_path = os.path.join(directory, filename)
                new_file_path = os.path.join(directory, new_filename)
                
                # Rename the file
                os.rename(old_file_path, new_file_path)
                print(f'Renamed: {old_file_path} -> {new_file_path}')
            else:
                print(f'No match for: {filename}')


def zip_folder(folder_path, output_path):
   
    # Get the base name of the folder
    folder_name = os.path.basename(folder_path)
    # Create the zip file name with "_RENAMED" appended
    zip_file_name = f"{folder_name}_RENAMED.zip"
    zip_file_path = os.path.join(output_path, zip_file_name)
    
    # Zip the folder
    with zipfile.ZipFile(zip_file_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, _, files in os.walk(folder_path):
            for file in files:
                file_path = os.path.join(root, file)
                zipf.write(file_path, os.path.relpath(file_path, folder_path))
    
    print(f"Zipped folder to {zip_file_path}")
    
   
def cleanup_directory(directory, original_zip, final_zip):
    """
    Deletes all contents of the directory except for the original zip file and the final renamed zip file.
    
    Parameters:
    directory (str): Path to the directory to clean up.
    original_zip (str): Name of the original zip file to keep.
    final_zip (str): Name of the final renamed zip file to keep.
    """
    for item in os.listdir(directory):
        item_path = os.path.join(directory, item)
        if item != original_zip and item != final_zip:
            if os.path.isdir(item_path):
                shutil.rmtree(item_path)
            else:
                os.remove(item_path)
            print(f"Deleted: {item_path}")


#Calling all the functions-

unzip_file(zip_file_path, extract_to_path)

rename_files_in_directory(directory_path)


zip_folder(os.path.join(extract_to_path, filename), extract_to_path) 
            

cleanup_directory(extract_to_path, f"{filename}.zip", final_zip_file)