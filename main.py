import asyncio
import time
from nam1 import Logs, Zowoo, ThreadedSearch
from nam2 import multiprocessing
from nam3 import asyncio_task

def threading_task():
    print("=== ЗАДАЧА 1: Поиск слова 'error' ===")
    creator = Logs()
    creator.generate_files(50)          
    files = creator.file_list           
    search_word = "error"

    print("Запускаем обычный поиск...")
    zowoo = Zowoo(search_word)
    start_seq = time.perf_counter()
    zowoo.execute_search(files)
    duration_seq = time.perf_counter() - start_seq

    print("Запускаем поиск с 8 потоками...")
    thread = ThreadedSearch(search_word)
    start_thread = time.perf_counter()
    thread.execute_search(files, num_threads=8)
    duration_thread = time.perf_counter() - start_thread

    print("\n=== Результаты сравнения скорости ===")
    print(f"Однопоточный поиск: {duration_seq:.6f} сек.")
    print(f"Многопоточный поиск: {duration_thread:.6f} сек.\n")

def main():
    while True:
        print("Выберите задачу для выполнения:")
        print("1 — Поиск с потоками | 2 — Поиск с процессами | 3 — Асинхронный поиск | 0 — Выход")

        choice = input("Ваш выбор: ")

        if choice == "1":
            threading_task()
        elif choice == "2":
            multiprocessing()
        elif choice == "3":
            asyncio.run(asyncio_task())
        elif choice == "0":
            print("Выход")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")

if __name__ == '__main__':
    main()