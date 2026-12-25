import os, shutil
os.makedirs("/output", exist_ok=True)
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cat-entry.png")
shutil.copyfile(src, "/output/entry.png")
