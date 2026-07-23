import os
import re

#change this to the directory of your annotated images

directorypath = r"C:\Users\mridu\Documents\Graymatics\Downloads Office\Grupo Energia Task 4_v1_voc\train"

#ORTOFOTO_UFV_ITUMBIARA_GO_1000_9500_jpg.rf.f05de96878b3a646c2796e25cd69567f

def rename_files_in_directory(directory):
    #Edit the 'pattern' variable's first part (UFV_JAU_I_ in this case) whith whatever is the constant in your files
    pattern = re.compile(r'(ORTOFOTO_UFV_ITUMBIARA_GO_\d+_\d+)_jpg\.rf\.[a-f0-9]+')   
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


rename_files_in_directory(directorypath)
