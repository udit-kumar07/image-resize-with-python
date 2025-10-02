# image-resize-with-python
To complete the task, I first created a Python script in Jupyter Notebook using the Pillow (PIL) library to handle image resizing and the Pathlib module to manage files and folders. 
I set the input folder path where all original images are stored and created an output folder where the resized images would be saved.
Then, I wrote a function to collect all image files from the given directory and another function to open each image, correct its orientation, and resize it either by keeping the aspect ratio or forcing exact dimensions, depending on the settings.
I also added options to change the output format (like JPEG or PNG), set image quality, and decide whether to overwrite existing files or just preview the actions.
Finally, I executed the script, which looped through all the images in the folder, processed them according to the chosen settings, and saved the resized versions into the output folder, completing the batch image resizer tool successfully.
