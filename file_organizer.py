


import os
import shutil


folder = r"C:\Users\Admin\Desktop\test_files"

files = os.listdir(folder)




for file in files:
        
    if os.path.isdir(os.path.join(folder , file)):
        continue

    
    extension = os.path.splitext(file)[1].lower()
    
    print("File:" , file , "|" ,"Extension:" , extension)
    
    
    
    
    
    if extension == ".pdf":
        
        destination_folder = os.path.join(folder , "Documents")
        os.makedirs(destination_folder , exist_ok= True )
        
        shutil.move(os.path.join(folder , file),
        os.path.join(destination_folder , file)
                    
                    )
        
        
        
        
    elif extension == ".jpg" or extension == ".png":
         
         destination_folder = os.path.join(folder , "Images")
         os.makedirs(destination_folder , exist_ok= True )
        
         shutil.move(os.path.join(folder , file) ,
                    os.path.join(destination_folder , file)
             
             )
         
         
         
         
         
    elif extension == ".txt":
         
         destination_folder = os.path.join(folder , "text_files")
         os.makedirs(destination_folder , exist_ok=True )
         
         shutil.move(os.path.join(folder , file),
                     os.path.join(destination_folder , file)
                     )
         
         
         
         
         
    elif extension == ".xlsx" or extension == ".csv":
        
        destination_folder = os.path.join(folder , "spreadsheets")
        os.makedirs(destination_folder , exist_ok=True )
        
        shutil.move(os.path.join(folder , file),
                    os.path.join(destination_folder , file)
                    )
        
        
        
    else :
        
        print("Unknown file type:" , file)
        
      
        
         
      
        
         
         
    

    



    
    
