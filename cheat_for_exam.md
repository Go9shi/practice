Отлично! Вот краткая шпаргалка для вашего экзамена, структурированная по всем пунктам, которые упомянул преподаватель:

## 📝 ШПАРГАЛКА ДЛЯ ЭКЗАМЕНА ПО ПРОГРАММИРОВАНИЮ

---

### 🔤 **ОПРЕДЕЛЕНИЕ 1: DRY (Don't Repeat Yourself)**

**Расшифровка:** Don't Repeat Yourself (Не повторяйся)

**Суть:** Избегать дублирования кода. Если одна и та же логика используется в нескольких местах - выносим в функцию/класс/модуль.

**✅ Пример соблюдения DRY:**
```python
def calculate_area(radius):
    return 3.14 * radius ** 2

circle1_area = calculate_area(5)
circle2_area = calculate_area(10)
```

**❌ Пример нарушения DRY:**
```python
circle1_area = 3.14 * 5 ** 2
circle2_area = 3.14 * 10 ** 2
# Дублирование формулы!
```

---

### 🔤 **ОПРЕДЕЛЕНИЕ 2: KISS (Keep It Simple, Stupid)**

**Расшифровка:** Keep It Simple, Stupid (Делай проще, глупыш)

**Суть:** Код должен быть максимально простым и понятным. Не усложняй без необходимости!

**✅ Пример соблюдения KISS:**
```python
# Простой и понятный цикл
result = []
for num in numbers:
    if num % 2 == 0:
        result.append(num * 2)
```

**❌ Пример нарушения KISS:**
```python
# Слишком сложный однострочник
result = [num * 2 for num in numbers if num % 2 == 0 and num > 0 and num < 100 and (lambda x: x)(num) is not None]
```

**🔄 Преобразование генератора в цикл (пример):**
```python
# Было (генератор):
squares = [x**2 for x in range(10) if x % 2 == 0]

# Стало (простой цикл):
squares = []
for x in range(10):
    if x % 2 == 0:
        squares.append(x**2)
```

---

### 🧱 **ОПРЕДЕЛЕНИЕ 3: ООП (Объектно-Ориентированное Программирование)**

**Расшифровка:** Объектно-Ориентированное Программирование

**4 ОСНОВНЫХ ПРИНЦИПА:**

#### 1️⃣ **ИНКАПСУЛЯЦИЯ**
- **Суть:** Сокрытие внутренней реализации объекта и предоставление интерфейса для работы с ним.
- **Python реализация:** `@property`, `@setter`, приватные атрибуты (`_attribute`, `__attribute`)
```python
class Cat:
    def __init__(self, age):
        self._age = age  # приватный атрибут
    
    @property
    def age(self):  # геттер
        return self._age
    
    @age.setter
    def age(self, value):  # сеттер с валидацией
        if value > self._age:
            self._age = value
```

#### 2️⃣ **НАСЛЕДОВАНИЕ**
- **Суть:** Создание новых классов на основе существующих, наследуя их свойства и методы.
- **Python реализация:** `class Child(Parent)`
```python
class Animal:
    def speak(self):
        pass

class Cat(Animal):  # наследуем от Animal
    def speak(self):
        return "Meow!"
```

#### 3️⃣ **ПОЛИМОРФИЗМ**
- **Суть:** Возможность использовать объекты разных классов через единый интерфейс.
- **Python реализация:** Перегрузка методов, duck typing
```python
def make_sound(animal):
    return animal.speak()  # работает с любым объектом, имеющим метод speak()

cat = Cat()
dog = Dog()  # Dog тоже имеет метод speak()
print(make_sound(cat))  # Meow!
print(make_sound(dog))  # Woof!
```

#### 4️⃣ **АБСТРАКЦИЯ**
- **Суть:** Упрощение сложных систем путем выделения существенных характеристик и скрытия деталей.
- **Python реализация:** Абстрактные базовые классы (ABC), интерфейсы
```python
from abc import ABC, abstractmethod

class Predator(ABC):  # абстрактный класс
    @abstractmethod
    def hunt(self):  # абстрактный метод
        pass

class Cat(Predator):
    def hunt(self):  # обязательная реализация
        return "Hunting mice..."
```

---

### 🐍 **ПРАКТИЧЕСКОЕ ЗАДАНИЕ ПО ООП (пример)**

```python
# Пример задания: создать класс BankAccount с принципами ООП

class BankAccount:
    def __init__(self, owner, balance=0):
        self._owner = owner    # инкапсуляция
        self._balance = balance
    
    @property
    def owner(self):  # только для чтения
        return self._owner
    
    @property
    def balance(self):  # только для чтения
        return self._balance
    
    def deposit(self, amount):  # инкапсуляция логики
        if amount > 0:
            self._balance += amount
            return True
        return False
    
    def withdraw(self, amount):
        if 0 < amount <= self._balance:
            self._balance -= amount
            return True
        return False

# Наследование: специализированный счет
class SavingsAccount(BankAccount):  # наследование
    def __init__(self, owner, balance=0, interest_rate=0.05):
        super().__init__(owner, balance)  # вызов родительского конструктора
        self._interest_rate = interest_rate
    
    def apply_interest(self):  # собственный метод
        self._balance += self._balance * self._interest_rate
        return self._balance

# Полиморфизм в действии
def account_info(account):
    return f"Владелец: {account.owner}, Баланс: ${account.balance}"

checking = BankAccount("Alice", 1000)
savings = SavingsAccount("Bob", 5000)

print(account_info(checking))  # работает с обоими типами
print(account_info(savings))
```

---

### 🌐 **DJANGO (общий принцип работы)**

**Архитектура Django (MTV):**
- **M (Model)** - данные и бизнес-логика
- **T (Template)** - представление (HTML + шаблонизатор)
- **V (View)** - обработчик запросов, связывает Model и Template

**Как работает запрос:**
1. **WSGI сервер** (например, Gunicorn) принимает HTTP-запрос
2. **URL Router** сопоставляет URL с соответствующим view
3. **View** обрабатывает запрос:
   - Получает данные из модели
   - Передает данные в шаблон
   - Возвращает HTTP-ответ
4. **Middleware** обрабатывает запрос/ответ на каждом этапе (аутентификация, CSRF-защита и т.д.)
5. **Template Engine** рендерит HTML с данными
6. **Response** отправляется обратно клиенту

**Ключевые компоненты:**
- **Settings.py** - конфигурация проекта
- **URLconf** - маршрутизация запросов
- **Views** - бизнес-логика обработки запросов
- **Templates** - система шаблонов
- **Static/Media files** - статические файлы
- **Admin panel** - встроенная админка

**Важно понимать:**
- Django следует принципу "Convention over Configuration" (конвенции важнее конфигурации)
- Middleware работает как конвейер обработки запросов
- Шаблонизатор Django безопасен по умолчанию (автоматический escape)
- Django - "batteries-included" фреймворк (много встроенных функций)

---

### 💡 **СОВЕТЫ ДЛЯ ЭКЗАМЕНА:**

1. **DRY/KISS:** Объясняй своими словами + приводи простые примеры
2. **ООП:** Помни 4 принципа, умей привести примеры для каждого
3. **Практическое задание:** Начинай с простого класса, постепенно добавляй принципы
4. **Django:** Говори о потоке обработки запроса, а не о деталях реализации
5. **Главное:** Показывай понимание, а не зазубривание!

Удачи на экзамене! 🚀