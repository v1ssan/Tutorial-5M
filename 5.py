"""
In this exercise, you'll write a recursive function that finds
how deep a directory structure goes

We define "depth" as:
- A folder with no subfolders → depth = 1
- A folder containing another folder → depth = 2
- And so on...

Example:
If we have a folder structure like:
test_dir/
    └── a/
        └── b/
            └── c/
                └── d/
Then, the maximum depth is 5 (test_dir + 4 subfolders).

---

Your Task:
1. Import the `os` module.
2. Write a function `folder_depth(path)` that:
   - Returns 1 if the folder has no subfolders.
   - Otherwise, returns 1 + the *maximum depth* among its subfolders.
   - Uses recursion to go deeper into subdirectories.

3. Test it by running:
print(folder_depth('test_dir'))


Hints:
- Use os.listdir(path) to list everything inside a folder.
- Use os.path.join(path, name) to get the full path.
- Use os.path.isdir(path) to check if something is a folder.
- Base case: if there are no subfolders, return 1.
"""
import os

def folder_depth(path):
    pass