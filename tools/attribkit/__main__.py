import os, sys

if not __package__:  # run as `python -I tools/attribkit ...`: make the package importable
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from attribkit.cli import main

sys.exit(main())
