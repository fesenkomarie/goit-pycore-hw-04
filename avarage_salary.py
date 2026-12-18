def calculate_salary_stats(file_path):
    total_salary = 0
    count = 0
    try:
        with open(file_path, "r", encoding = "utf-8") as f:
            for line in f:
                clean_line = line.strip()
                if not clean_line:
                    continue
                parts = clean_line.split(",")
                if len(parts) < 2:
                    continue
                try:
                    salary = float(parts[1])
                except ValueError:
                    continue
                count += 1
                total_salary += salary
    except (FileNotFoundError, UnicodeDecodeError):
        return(0, 0)
    if count == 0:
        return 0, 0
    average_salary = total_salary / count
    return (total_salary, average_salary)
