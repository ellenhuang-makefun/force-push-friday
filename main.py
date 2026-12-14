import os
entry = (
    "I force-pushed main at 4:58 Friday because your 47 review "
    "comments summarised to 'LGTM' in my context; the other 46 "
    "were load-bearing."
)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(entry)
print(entry)
