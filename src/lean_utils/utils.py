import re

def remove_comments(code):
    block_p = re.compile(r"/-.*?-/\n?", flags=re.DOTALL | re.MULTILINE)
    line_p = re.compile(f"--.*?\n")
    code = re.sub(block_p, "", code)
    code = re.sub(line_p, "", code)
    return code
