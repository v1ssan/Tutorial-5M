"""
root/
    └── level_1/
        └── level_2/
            └── ...
"""
import os

def make_deep_directory(root="test_dir", depth=10):
    current = root
    os.makedirs(current, exist_ok=True)
    for i in range(1, depth + 1):
        current = os.path.join(current, f"level_{i}")
        os.makedirs(current, exist_ok=True)
        
    print(f"created nested directories up to depth {depth} under {root}")


make_deep_directory("test_dir", 10)