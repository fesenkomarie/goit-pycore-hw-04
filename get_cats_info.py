def get_cats_info(path):
    cats = []
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                clean_line = line.strip()
                if not clean_line:
                    continue
                parts = clean_line.split(",")
                if len(parts) < 3:
                    continue
                cat_id = parts[0].strip()
                cat_name = parts[1].strip()
                cat_age = parts[2].strip()
                cats.append({ "id": cat_id, "name": cat_name, "age": cat_age })
    except (FileNotFoundError, UnicodeDecodeError):
        return []
    return cats
