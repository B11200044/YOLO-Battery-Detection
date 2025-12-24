import os
import random
import shutil

data_path = './data'               # 填寫自己的位置
train_path = './data/train'        # 填寫自己的位置
valid_path = './data/valid'        # 填寫自己的位置

# 清理並創建目錄
if os.path.exists(train_path):
    shutil.rmtree(train_path)
if os.path.exists(valid_path):
    shutil.rmtree(valid_path)
os.makedirs(os.path.join(train_path, 'images'))
os.makedirs(os.path.join(train_path, 'labels'))
os.makedirs(os.path.join(valid_path, 'images'))
os.makedirs(os.path.join(valid_path, 'labels'))

# 獲取所有文件（支持 .png 和 .jpg）
files = [os.path.splitext(file)[0]
         for file in os.listdir(os.path.join(data_path, "images"))
         if file.endswith('.png') or file.endswith('.jpg')]
random.shuffle(files)

# 分割數據
mid = int(len(files) * 0.8)

for file in files[:mid]:
    for ext in ['.png', '.jpg']:
        source = os.path.join(data_path, "images", f'{file}{ext}')
        target = os.path.join(train_path, "images", f'{file}{ext}')
        if os.path.exists(source):
            print(source, target)
            shutil.copy(source, target)

    source = os.path.join(data_path, "labels", f'{file}.txt')
    target = os.path.join(train_path, "labels", f'{file}.txt')
    if os.path.exists(source):
        print(source, target)
        shutil.copy(source, target)

for file in files[mid:]:
    for ext in ['.png', '.jpg']:
        source = os.path.join(data_path, "images", f'{file}{ext}')
        target = os.path.join(valid_path, "images", f'{file}{ext}')
        if os.path.exists(source):
            print(source, target)
            shutil.copy(source, target)

    source = os.path.join(data_path, "labels", f'{file}.txt')
    target = os.path.join(valid_path, "labels", f'{file}.txt')
    if os.path.exists(source):
        print(source, target)
        shutil.copy(source, target)