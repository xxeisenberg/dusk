import os
import humanize

def get_size(path):
    total = 0

    try:
        with os.scandir(path) as entries:
            for entry in entries:
                if entry.is_symlink():
                    continue

                if entry.is_dir():
                    total += get_size(entry.path)
                else:
                    total += entry.stat().st_size

    except PermissionError:
        pass

    return total


if __name__ == "__main__":
    size = get_size("/home/jay/code")
    print(humanize.naturalsize(size))