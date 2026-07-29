def read_logs(path):
    """Generator that yields log lines one by one."""
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            yield line.strip()
