
import os, random, shutil

source = "raw_dataset"
train = "../dataset/train"
test = "../dataset/test"

split_ratio = 0.8

for cls in os.listdir(source):
    files = os.listdir(os.path.join(source, cls))
    random.shuffle(files)
    split = int(len(files)*split_ratio)

    for f in files[:split]:
        shutil.copy(os.path.join(source, cls, f), os.path.join(train, cls))
    for f in files[split:]:
        shutil.copy(os.path.join(source, cls, f), os.path.join(test, cls))

print("Dataset split completed")
