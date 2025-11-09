
import cv2
import os
from PIL import Image

#os.chdir(r'images')
#path = r'images'

os.chdir(r'C:\Users\Suman Kaul\Desktop\Python Projects\Python OpenCV\Basics\images')
path = r'C:\Users\Suman Kaul\Desktop\Python Projects\Python OpenCV\Basics\images'

mean_h = 0
mean_w = 0

num_of_imgs = len(os.listdir('.'))
for file in os.listdir('.'):
    img = Image.open(os.path.join(path, file))
    width, height = img.size
    mean_w = mean_w + width
    mean_h = mean_h + height
    mean_w = mean_w//num_of_imgs
    mean_h = mean_h//num_of_imgs
    print(mean_w)
    print(mean_h)

for file in os.listdir('.'):
    if file.endswith('.jpg') or file.endswith('.jpeg') or file.endswith('.png'):
        img = Image.open(os.path.join(path,file))
        width, height = img.size
        print(width, height)
        imgResized = img.resize((mean_w, mean_h),Image.LANCZOS)
        imgResized.save(file, 'JPEG', quality = 95)
        print(img.filename.split('\\')[-1], "is resized")

def videoGenerator():
    video_Name = "myfirstvideo.avi"
    #os.chdir(r'images')
    os.chdir(r'C:\Users\Suman Kaul\Desktop\Python Projects\Python OpenCV\Basics\images')
    images = []
    for img in os.listdir('.'):
        if img.endswith('.jpg') or img.endswith('.jpeg') or img.endswith('.png'):
            images.append(img)
    print(images)
    frame = cv2.imread(os.path.join(".", images[0]))
    height, width, layers = frame.shape
    video = cv2.VideoWriter(video_Name, 0, 1, (width, height))
    for image in images:
        video.write(cv2.imread(os.path.join('.', image)))
    cv2.destroyAllWindows()
    video.release()
    print("That video has been released! Check your folder!")

videoGenerator()





