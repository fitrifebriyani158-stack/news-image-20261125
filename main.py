import os
os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
if os.path.isdir(os.environ.get("MAKEFUN_OUTPUT_DIR","/output")):
    import shutil
    shutil.copy2(os.path.join(os.path.dirname(__file__), "entry.png"), os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    print("Made it")