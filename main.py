import os
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "design_bot_free-1.txt")
exec(compile(open(_p, encoding="utf-8").read(), _p, "exec"))
