import cv2
import os
import shutil

Path = r'C:/Users/mridu/Documents/Graymatics/Downloads Office/segmentation_Mridul_2/segmentation_Mridul_2/UFV_SENTINELA_DO_SUL/jpgs'

# Path to the folder containing images
image_folder = Path

# Path to the destination folders
usable_folder = os.path.join(image_folder, "Usable")
unusable_folder = os.path.join(image_folder, "Unusable")
skeptical_folder = os.path.join(image_folder, "Skeptical")

# Create folders if they don't exist
os.makedirs(usable_folder, exist_ok=True)
os.makedirs(unusable_folder, exist_ok=True)
os.makedirs(skeptical_folder, exist_ok=True)

# Get a list of image files in the folder
image_files = [f for f in os.listdir(image_folder) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.tiff'))]

for image_file in image_files:
    image_path = os.path.join(image_folder, image_file)
    
    
    image = cv2.imread(image_path)
    cv2.imshow("Image", image)
    while True:
        # Wait for a key press
        key = cv2.waitKey(0)
        
        if key == 13:  # Enter key
            # Move to Usable folder
            shutil.move(image_path, os.path.join(usable_folder, image_file))
            print(f"Moved {image_file} to Usable folder.")
            break
        elif key == 32:  # Space key
            # Move to Unusable folder
            shutil.move(image_path, os.path.join(unusable_folder, image_file))
            print(f"Moved {image_file} to Unusable folder.")
            break
        elif key == 115:  # "S" key
            # Move to Skeptical folder
            shutil.move(image_path, os.path.join(skeptical_folder, image_file))
            print(f"Moved {image_file} to Skeptical folder.")
            break
        elif key == 27:  # ESC key to exit
            print("Exiting...")
            cv2.destroyAllWindows()
            exit()  # Exit the program
        
        # If any other key is pressed, do nothing and wait for a valid key press
        else:
            print("Invalid key, please press Enter, Space, S, or ESC.")

    # Close the current image window
    cv2.destroyAllWindows()

# Clean up any remaining windows
cv2.destroyAllWindows()

print(usable_folder)
