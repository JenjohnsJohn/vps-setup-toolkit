from pathlib import Path
from shutil import disk_usage
import sys


def preflight(path, minimum=2**30):
    if minimum < 0:
        raise ValueError("negative capacity")
    if not Path(path).is_dir():
        return "missing directory"
    if disk_usage(path).free < minimum:
        return "insufficient space"
    return "ready"


if __name__ == "__main__":
    result = preflight(sys.argv[1])
    print(result)
    sys.exit(int(result != "ready"))
