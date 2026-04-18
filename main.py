# List of image paths
list_images_paths = [
    "C:/user/documents/images/python/5.jpeg",
    "C:/user/documents/images/python/33.png",
    "C:/user/documents/images/python/3.jpeg",
    "C:/user/documents/images/python/48.png",
    "C:/user/documents/images/python/53.jpeg",
    "C:/user/documents/images/python/61.jpeg",
    "C:/user/documents/images/python/6.png",
    "C:/user/documents/images/python/74.jpeg",
    "C:/user/documents/images/python/8.jpeg",
    "C:/user/documents/images/python/19.jpeg",
    "C:/user/documents/images/python/20.png",
    "C:/user/documents/images/python/25.jpeg",
    "C:/user/documents/images/python/13.png",
    "C:/user/documents/images/python/32.jpeg",
    "C:/user/documents/images/python/41.png",
    "C:/user/documents/images/python/7.jpeg",
    "C:/user/documents/images/python/26.png",
    "C:/user/documents/images/python/52.jpeg",
    "C:/user/documents/images/python/11.png",
    "C:/user/documents/images/python/34.jpeg"
]

# Q1 - Select the first 10 paths
first_10 = list_images_paths[:10]
print("Q1 - First 10 paths:")
for path in first_10:
    print(path)
print("-" * 50)

# Q2 - Select the last 4 paths
last_4 = list_images_paths[-4:]
print("Q2 - Last 4 paths:")
for path in last_4:
    print(path)
print("-" * 50)

# Q3 - For the first path, print the file name and extension
import os

first_path = list_images_paths[0]
file_name = os.path.basename(first_path)
name, extension = os.path.splitext(file_name)

print("Q3 - First path details:")
print("File name:", name)
print("Extension:", extension)
print("-" * 50)

# Q4 - Separate JPEG and PNG images into two lists
jpeg_images = []
png_images = []

for path in list_images_paths:
    if path.endswith(".jpeg"):
        jpeg_images.append(path)
    elif path.endswith(".png"):
        png_images.append(path)

print("Q4 - JPEG images:")
for path in jpeg_images:
    print(path)

print("-" * 50)

print("Q4 - PNG images:")
for path in png_images:
    print(path)
print("-" * 50)
#Q5
list_sorted_image = []
for path in list_images_paths:
    list_sorted_image.append(path)

list_sorted_image.sort(key=lambda x: int(x.split("/")[-1].split(".")[0]))

print("Q5 - Sorted image paths:")
for path in list_sorted_image:
    print(path)
#Task 2
import os
import shutil

def move_file(src, dst):
    try:
        shutil.move(src, dst)
        print(f"File moved successfully from {src} to {dst}")
    except shutil.Error as e:
        print(f"Error moving file: {e}")
    except FileNotFoundError:
        print(f"Source file not found: {src}")
    except OSError as e:
        print(f"Error moving file: {e}")

list_paths = [
    'base/folder 1/level 1/level 2/level 3/level 4/data.txt',
    'base/folder 2/level 1/level 2/level 3/level 4/data.txt',
    'base/folder 3/level 1/level 2/level 3/data.txt',
    'base/folder 4/level 1/level 2/level 3/level 4/level 5/data.txt'
]

for src in list_paths:
    dst = os.path.dirname(os.path.dirname(src))
    move_file(src, dst)
