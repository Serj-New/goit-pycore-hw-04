from typing import Tuple

def total_salary(path: str) -> Tuple[int, float]:
    total = 0
    count = 0
    
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                
                if not line:
                    continue
                
                name, salary = line.split(",")
                total += int(salary)
                count += 1
        
        average = total / count if count > 0 else 0
        
        return total, average
    
    except FileNotFoundError:
        print("Файл не знайдено")
        return 0, 0
    
    except ValueError:
        print("Помилка у форматі даних")
        return 0, 0
    
# Перевірка
total, average = total_salary("./salary_file.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
