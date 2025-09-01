from collections import deque

def is_palindrome(value: str) -> bool:
    # обробляємо слово
    processed_value = value.replace(" ", "").lower()
    # отримуємо двосторонню чергу
    string_deque = deque(list(processed_value))
    # тепер порівнюємо перший і останній видалений елемент в черзі
    while len(string_deque) > 1:
        if string_deque.pop() != string_deque.popleft():
            return False
        return True
    
if __name__ == "__main__":
    user_input = input("Enter your string: ")
    if is_palindrome(user_input):
        print("String is palindrome")
    else:
        print("String is not palindrome")
