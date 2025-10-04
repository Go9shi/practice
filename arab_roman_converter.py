# чистый вайб-код, извините не успеваю сделать сам(

# Словарь соответствия арабских чисел римским (в порядке убывания)
ARAB_TO_ROMAN_MAP = [
    (1000, 'M'),
    (900, 'CM'),
    (500, 'D'),
    (400, 'CD'),
    (100, 'C'),
    (90, 'XC'),
    (50, 'L'),
    (40, 'XL'),
    (10, 'X'),
    (9, 'IX'),
    (5, 'V'),
    (4, 'IV'),
    (1, 'I')
]

# Словарь соответствия римских символов арабским числам
ROMAN_TO_ARAB_MAP = {
    'I': 1,
    'V': 5,
    'X': 10,
    'L': 50,
    'C': 100,
    'D': 500,
    'M': 1000
}

def to_roman(num):
    """Преобразует арабское число в римское."""
    if not (1 <= num <= 3999):
        raise ValueError("Число должно быть в диапазоне от 1 до 3999")
    
    result = []
    for value, symbol in ARAB_TO_ROMAN_MAP:
        count = num // value
        if count:
            result.append(symbol * count)
            num -= value * count
    return ''.join(result)

def from_roman(roman):
    """Преобразует римское число в арабское."""
    total = 0
    prev_value = 0
    for char in reversed(roman):
        value = ROMAN_TO_ARAB_MAP[char]
        if value < prev_value:
            total -= value
        else:
            total += value
        prev_value = value
    return total

# Тестирование
if __name__ == "__main__":
    # Пример из задачи
    roman_tests = ["IV", "IX", "XLII", "XCIX", "MMXXIII"]

    print("Римские в арабские:")
    for r in roman_tests:
        arabic = from_roman(r)
        print(f"{r} → {arabic}")

    print("\nАрабские в римские (для проверки):")
    arabic_tests = [4, 9, 42, 99, 2023]
    for a in arabic_tests:
        roman = to_roman(a)
        print(f"{a} → {roman}")