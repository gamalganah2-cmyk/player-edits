```python
import glob, os
here = os.path.dirname(os.path.abspath(__file__))
files = glob.glob(os.path.join(here, "design_bot_free*.txt"))
files.sort(key=os.path.getsize, reverse=True)
exec(compile(open(files[0], encoding="utf-8").read(), files[0], "exec"))
```
