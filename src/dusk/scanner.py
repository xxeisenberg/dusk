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

def scan_directory(path):
    items = []

    try:
        with os.scandir(path) as entries:
            for entry in entries:
                details = {"name": entry.name, "size": 0, "is_dir": False}
                if entry.is_symlink():
                    continue

                if entry.is_dir():
                    size = get_size(entry.path)
                    details["size"] = size
                    details["is_dir"] = True
                    items.append(details)
                else:
                    size = entry.stat().st_size
                    details["size"] = size
                    items.append(details)

    except PermissionError:
        pass

    items.sort(key=lambda x: x["size"], reverse=True)
    return items


if __name__ == "__main__":
    print(scan_directory("/home/jay/Pictures"))
