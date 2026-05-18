from typing import List, Dict

def get_cats_info(path: str) -> List[Dict[str, str]]:
    cats = []
    
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                
                if not line:
                    continue
                
                cat_id, name, age = line.split(",")
                
                cats.append({
                    "id": cat_id,
                    "name": name,
                    "age": age
                })
        
        return cats
    
    except FileNotFoundError:
        print("Файл не знайдено")
        return []
    
    except ValueError:
        print("Помилка у форматі файлу")
        return []
    
# Перевірка
cats_info = get_cats_info("./cats_file.txt")
print(cats_info)