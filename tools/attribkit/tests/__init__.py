import os, sys

TOOLS = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W = os.path.dirname(TOOLS)
MAIN = os.path.join(W, "attrib", "out", "main")
if TOOLS not in sys.path: sys.path.insert(0, TOOLS)


def sprint_module():
    """attrib/replay_attrib.py (read-only reference implementation), or None if absent."""
    try:
        sys.dont_write_bytecode = True
        sys.path.insert(0, os.path.join(W, "attrib"))
        import replay_attrib
        return replay_attrib
    except Exception:
        return None
