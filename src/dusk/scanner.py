import os
import humanize

def get_size(path):
    total = 0
    complete = True

    try:
        with os.scandir(path) as entries:
            for entry in entries:
                if entry.is_symlink():
                    continue

                if entry.is_dir():
                    size, completed = get_size(entry.path)
                    total += size

                    if not completed:
                        complete = False
                else:
                    total += entry.stat().st_size

    except PermissionError:
        return (total, False)

    return (total, complete)

def scan_directory(path):
    items = []
    total_size = 0

    try:
        with os.scandir(path) as entries:
            for entry in entries:
                if entry.is_symlink():
                    continue
                details = {"name": entry.name, "size": 0, "is_dir": False}

                if entry.is_dir():
                    size, complete = get_size(entry.path)
                    if complete == False:
                        details["accessible"] = False
                    details["size"] = size
                    details["is_dir"] = True
                    total_size += size
                    items.append(details)
                else:
                    size = entry.stat().st_size
                    details["size"] = size
                    total_size += size
                    items.append(details)

    except PermissionError:
        pass

    for item in items:
        try:
            item["percentage"] = round((item["size"]/total_size)*100, 2)
        except ZeroDivisionError:
            item["percentage"] = 0.00

    items.sort(key=lambda x: x["size"], reverse=True)
    return (total_size, items)


if __name__ == "__main__":
    print(scan_directory("/home/jay/Pictures"))
