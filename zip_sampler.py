import zipfile
import random
import argparse
import os

def sample_images_from_zip(input_zip, output_zip, sample_size=1000):
    """
    Reads a zip file, selects a random sample of files, and saves them 
    to a new zip file securely nested inside a parent folder.
    
    Parameters:
    - input_zip (str): The file path to the source zip file.
    - output_zip (str): The file path where the new zip file will be saved.
    - sample_size (int): The number of files to randomly select (default is 1000).
    """
    print(f"Opening '{input_zip}'...")
    
    # Step 1: Open the input zip file in read mode
    with zipfile.ZipFile(input_zip, 'r') as source_zip:
        
        # Step 2: Get a list of all files (ignoring directories)
        all_files = [file_name for file_name in source_zip.namelist() if not file_name.endswith('/')]
        
        # Step 3: Check if we have enough files, adjust if necessary
        if len(all_files) < sample_size:
            print(f"Notice: Found only {len(all_files)} files. Copying all of them.")
            sample_size = len(all_files)
            
        # Step 4: Randomly sample the files
        selected_files = random.sample(all_files, sample_size)
        print(f"Selected {sample_size} random files. Generating new zip...")
        
        # Step 5: Determine the nested folder name based on the output file
        # Example: '/workspace/.../landscape_pictures_1000.zip' becomes 'landscape_pictures_1000'
        base_zip_name = os.path.basename(output_zip)
        internal_folder_name = os.path.splitext(base_zip_name)[0]
        
        # Step 6: Create the new output zip file
        with zipfile.ZipFile(output_zip, 'w', zipfile.ZIP_DEFLATED) as dest_zip:
            
            for file_name in selected_files:
                # Read the raw byte data of the image from the source zip
                file_data = source_zip.read(file_name)
                
                # Extract just the filename itself (e.g., 'image01.jpg') 
                # This drops any internal paths the source zip might have had
                just_the_image_name = os.path.basename(file_name)
                
                # Construct the new nested path (forcing forward slash for zip standards)
                # Example: 'landscape_pictures_1000/image01.jpg'
                nested_file_path = f"{internal_folder_name}/{just_the_image_name}"
                
                # Write the image data into the new zip under the nested path
                dest_zip.writestr(nested_file_path, file_data)
                
    print(f"Success! A new zip file has been created at '{output_zip}'.")
    print(f"Inside the zip, your files are neatly stored in the '{internal_folder_name}/' folder.")

# ==========================================
# Command-Line Execution Setup
# ==========================================
if __name__ == "__main__":
    # Initialize the argument parser
    parser = argparse.ArgumentParser(description="Extract a random sample of images and place them in a nested folder within a new zip file.")
    
    # Define the two required parameters
    parser.add_argument('--input_zip', type=str, required=True, help="Path to the source zip file")
    parser.add_argument('--output_zip', type=str, required=True, help="Destination path for the new zip file")
    
    # Parse the arguments provided in the terminal
    args = parser.parse_args()
    
    # Execute the core function
    sample_images_from_zip(args.input_zip, args.output_zip, sample_size=1000)