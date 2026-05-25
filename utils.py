# utils.py
import os
import time

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def slow_print(text, delay=0.025):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def get_int_input(prompt, default=None, min_val=None, max_val=None):
    while True:
        try:
            val = input(prompt).strip()
            if not val and default is not None:
                return default
            num = int(val)
            if min_val is not None and num < min_val:
                print(f"❌ Minimum: {min_val}")
                continue
            if max_val is not None and num > max_val:
                print(f"❌ Maksimum: {max_val}")
                continue
            return num
        except ValueError:
            print("❌ Podaj poprawną liczbę!")