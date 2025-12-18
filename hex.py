"""
Модуль для работы с цветами.
"""

from typing import Tuple

def is_gray(hex_color: str) -> bool:
    """
    Проверяет, является ли цвет серым.
    
    Аргументы:
        hex_color: Строка формата "#HHHHHH"
    
    Возвращает:
        True если цвет серый, иначе False
    """
    hex_color = hex_color.lstrip('#').upper()
    
    if len(hex_color) != 6:
        raise ValueError("Цвет должен быть в формате #HHHHHH")
    
    valid_chars = set('0123456789ABCDEF')
    for char in hex_color:
        if char not in valid_chars:
            raise ValueError(f"Недопустимый символ '{char}'")
    
    r = hex_color[0:2]
    g = hex_color[2:4]
    b = hex_color[4:6]
    
    return r == g == b

def to_gray(hex_color: str) -> Tuple[int, int, int]:
    """
    Определяет, какие значения нужно прибавить к каждой составляющей,
    чтобы цвет стал серым.
    
    Аргументы:
        hex_color: Строка формата "#HHHHHH"
    
    Возвращает:
        Кортеж (dr, dg, db) - значения для добавления к R, G, B
    """
    hex_color = hex_color.lstrip('#').upper()
    
    if len(hex_color) != 6:
        raise ValueError("Цвет должен быть в формате #HHHHHH")
    
    valid_chars = set('0123456789ABCDEF')
    for char in hex_color:
        if char not in valid_chars:
            raise ValueError(f"Недопустимый символ '{char}'")
    
    # Преобразуем в десятичные
    r = int(hex_color[0:2], 16)
    g = int(hex_color[2:4], 16)
    b = int(hex_color[4:6], 16)
    
    # Вычисляем среднее
    avg = (r + g + b) // 3
    
    # Вычисляем разницу
    dr = avg - r
    dg = avg - g
    db = avg - b
    
    return dr, dg, db