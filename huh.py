import tkinter as tk
from tkinter import Menu, Toplevel, messagebox
from PIL import Image, ImageTk

# Структура данных с изображениями и описаниями
categories = {
    "Светофоры": {
        "Зеленый свет": {
            "image": "traffic_light_green.png",
            "description": "Зеленый свет означает, что можно переходить дорогу."
        },
        "Красный свет": {
            "image": "traffic_light_red.png",
            "description": "Красный свет означает, что переходить нельзя."
        }
    },
    "Перекрестки": {
        "Регулируемый перекресток": {
            "image": "regul_cross.png",
            "description": "На регулируемом перекрестке дежурит регулировщик."
        },
        "Нерегулируемый перекресток": {
            "image": "unregul_cross.png",
            "description": "На нерегулируемом перекрестке нужно соблюдать правила и смотреть по сторонам."
        }
    },
    "Знаки": {
        "Пешеходный переход": {
            "image": "z_sign_pesh.png",
            "description": "Этот знак означает пешеходный переход, и его нужно уважать."
        },
        "Осторожно, дорога": {
            "image": "z_sign_ostor.png",
            "description": "Знак предупреждает о необходимости аккуратно переходить дорогу."
        }
    }
}

# Создаем основное окно
root = tk.Tk()
root.title("Обучение правилам на перекрестке")
root.geometry("900x700")

# Главное изображение и описание
img_label = tk.Label(root)
img_label.pack(pady=10)

desc_label = tk.Label(root, text="", wraplength=800, justify="left")
desc_label.pack(pady=10)

# Функция для отображения выбранного элемента
def show_item(category, item):
    # Загружаем изображение
    try:
        img_path = categories[category][item]["image"]
        image = Image.open(img_path)
        image = image.resize((400, 300), Image.ANTIALIAS)
        photo = ImageTk.PhotoImage(image)
        img_label.config(image=photo)
        img_label.image = photo  # Не удалять ссылку
    except Exception as e:
        img_label.config(image='', text="Изображение не найдено")
    # Обновляем описание
    desc_label.config(text=categories[category][item]["description"])

# Создаем меню
mainmenu = tk.Menu(root)
root.config(menu=mainmenu)

# Меню "Файл"
filemenu = tk.Menu(mainmenu, tearoff=0)
filemenu.add_command(label="Открыть")
filemenu.add_command(label="Сохранить")
filemenu.add_separator()
filemenu.add_command(label="Выход", command=root.destroy)
mainmenu.add_cascade(label="Файл", menu=filemenu)

# Функция для создания подпунктов меню
def create_submenu(parent_menu, category_name):
    submenu = tk.Menu(parent_menu, tearoff=0)
    for item_name in categories[category_name]:
        submenu.add_command(label=item_name, command=lambda c=category_name, i=item_name: show_item(c, i))
    parent_menu.add_cascade(label=category_name, menu=submenu)

# Создаем пункты меню "Светофоры", "Перекрестки", "Знаки"
for category in categories:
    create_submenu(mainmenu, category)

# Навигационные кнопки внизу
nav_frame = tk.Frame(root, height=50, bg='lightgrey')
nav_frame.pack(side="bottom", fill="x")

def back_to_menu():
    # Можно очищать отображение или показывать главное меню
    img_label.config(image='', text='')
    desc_label.config(text='')

btn_home = tk.Button(nav_frame, text="Главное меню", command=back_to_menu)
btn_home.pack(side="left", padx=10, pady=10)

# Запуск
tk.mainloop()