import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import os
import random
from PIL import Image, ImageTk, ImageSequence
import pygame

class GoogleHorrorGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Google Launcher v1.0.4")
        self.root.geometry("600x400")
        self.root.configure(bg="#202124")
        
        self.click_count = 0
        pygame.mixer.init()
        
        # Разрешен ли выход из игры
        self.allow_exit = True

        # Настройка проклятого глитч-текста
        self.glitch_text = "Я   у ж е   з а   т в о е й   с п и н о й"
        self.glitch_index = 0
        self.glitch_typing_active = False
        
        # Состояние ожидания второго скримера
        self.waiting_for_second_jumpscare = False

        # Переменные для GIF-анимации
        self.gif_frames = []
        self.gif_index = 0

        # Перехватываем закрытие окна (крестик или Alt+F4)
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

        # Запускаем игру с фальшивого экрана загрузки
        self.create_loading_screen()

    def create_loading_screen(self):
        self.loading_label = tk.Label(self.root, text="Подключение к серверам Google...", font=("Arial", 14), fg="white", bg="#202124")
        self.loading_label.pack(pady=(120, 10))

        style = ttk.Style()
        style.theme_use('default')
        style.configure("Horizontal.TProgressbar", background="#4285F4", troughcolor="#303134", borderwidth=0, thickness=20)

        self.progress = ttk.Progressbar(self.root, orient="horizontal", length=400, mode="determinate", style="Horizontal.TProgressbar")
        self.progress.pack(pady=10)

        self.status_label = tk.Label(self.root, text="Проверка кэша безопасности...", font=("Arial", 10), fg="#9aa0a6", bg="#202124")
        self.status_label.pack(pady=5)

        self.update_loading(0)

    def update_loading(self, value):
        if value <= 100:
            self.progress['value'] = value
            if value == 30:
                self.status_label.config(text="Синхронизация данных пользователя...")
            elif value == 65:
                self.status_label.config(text="Обнаружен неизвестный процесс в фоновом режиме...")
                self.loading_label.config(fg="#ff4444")
            elif value == 85:
                self.status_label.config(text="Запуск интерфейса...")
                self.loading_label.config(fg="white")

            delay = 40 if value < 60 else 100
            self.root.after(delay, lambda: self.update_loading(value + 1))
        else:
            self.clear_window()
            self.create_main_screen()

    def create_main_screen(self):
        self.root.configure(bg="white")
        self.root.title("Google")

        if os.path.exists("ambient.mp3"):
            pygame.mixer.music.load("ambient.mp3")
            pygame.mixer.music.set_volume(0.4)
            pygame.mixer.music.play(-1)

        self.logo_label = tk.Label(self.root, text="Google", font=("Arial", 48, "bold"), bg="white", fg="#4285F4")
        self.logo_label.pack(pady=40)

        self.search_entry = tk.Entry(self.root, font=("Arial", 14), width=40, bd=1, relief="solid")
        self.search_entry.pack(pady=10)
        self.search_entry.focus()

        self.search_btn = tk.Button(self.root, text="Поиск в Google", command=self.trigger_glitch, font=("Arial", 10), bg="#f8f9fa", relief="groove")
        self.search_btn.pack(pady=10)

    def trigger_glitch(self):
        self.click_count += 1

        if self.click_count == 1:
            messagebox.showerror("Ошибка", "404: Соединение с сервером разорвано.\nПопробуйте еще раз.")
            self.search_entry.delete(0, tk.END)
            
        elif self.click_count == 2:
            self.allow_exit = False
            
            if os.path.exists("glitch_sound.mp3"):
                pygame.mixer.music.stop()
                pygame.mixer.music.load("glitch_sound.mp3")
                pygame.mixer.music.set_volume(0.6)
                pygame.mixer.music.play(-1)
            
            self.root.configure(bg="black")
            self.logo_label.config(text="G O O G L E . E X E", fg="red", bg="black")
            self.search_btn.config(text="БЕГИТЕ", fg="red", bg="black", activebackground="black", activeforeground="red")
            
            self.search_entry.config(bg="black", fg="red", insertbackground="red")
            self.search_entry.delete(0, tk.END)
            
            self.glitch_typing_active = True
            self.search_entry.bind("<Key>", self.type_glitch_text)
            
        elif self.click_count == 3:
            self.show_fake_results()

    def type_glitch_text(self, event):
        if self.glitch_typing_active:
            if event.keysym in ["BackSpace", "Shift_L", "Shift_R", "Control_L", "Control_R", "Alt_L", "Alt_R"]:
                return "break"
                
            if self.glitch_index < len(self.glitch_text):
                self.search_entry.insert(tk.END, self.glitch_text[self.glitch_index])
                self.glitch_index += 1
                
            return "break"

    def show_fake_results(self):
        self.glitch_typing_active = False
        self.clear_window()
        
        self.root.configure(bg="#1a1a1a")
        self.root.title("Google: Результаты поиска")

        top_logo = tk.Label(self.root, text="G o o g l e . e x e", font=("Arial", 18, "bold"), fg="red", bg="#1a1a1a")
        top_logo.pack(anchor="w", padx=20, pady=15)

        stats_label = tk.Label(self.root, text="Результатов: примерно 0 (за 0.00 сек). Выхода нет.", font=("Arial", 9), fg="#888888", bg="#1a1a1a")
        stats_label.pack(anchor="w", padx=20, pady=(0, 15))

        results = [
            {"title": "1. Как выжить в комнате с Ним? Инструкция...", "desc": "Если вы видите это сообщение, значит процесс уже запущен. Не оборачивайтесь. Не смотрите в углы комнаты. Оно уже..."},
            {"title": "2. Служба спасения 112 больше недоступна", "desc": "Внимание! Все каналы связи с внешним миром заблокированы удаленным пользователем. Никто не приедет на помощь."},
            {"title": "3. ОНО СТОИТ ПРЯМО ЗА ТВОЕЙ СПИНОЙ", "desc": "Посмотри в отражение монитора. Ты ведь чувствуешь это дыхание? Кликни сюда, чтобы обернуться."}
        ]

        for res in results:
            frame = tk.Frame(self.root, bg="#1a1a1a")
            frame.pack(anchor="w", padx=20, pady=10, fill="x")

            title_lbl = tk.Label(frame, text=res["title"], font=("Arial", 14, "underline"), fg="#4b9fe1", bg="#1a1a1a", cursor="hand2")
            title_lbl.pack(anchor="w")
            title_lbl.bind("<Button-1>", lambda event: self.trigger_jumpscare())

            desc_lbl = tk.Label(frame, text=res["desc"], font=("Arial", 10), fg="#bbbbbb", bg="#1a1a1a", justify="left", wraplength=550)
            desc_lbl.pack(anchor="w", pady=2)

    def trigger_jumpscare(self):
        self.clear_window()
        self.root.configure(bg="black")
        self.root.attributes('-fullscreen', True)
        
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        if os.path.exists("scream.mp3"):
            pygame.mixer.music.stop()
            pygame.mixer.music.load("scream.mp3")
            pygame.mixer.music.set_volume(1.0)
            pygame.mixer.music.play()

        try:
            pil_img = Image.open("scary.jpg")
            pil_img = pil_img.resize((screen_width, screen_height), Image.Resampling.LANCZOS)
            self.scary_image = ImageTk.PhotoImage(pil_img)
            
            self.image_label = tk.Label(self.root, image=self.scary_image, bg="black")
            self.image_label.pack(fill="both", expand=True)
        except Exception as e:
            self.image_label = tk.Label(self.root, text="ВЫХОДА НЕТ", font=("Courier", 80, "bold"), fg="darkred", bg="black")
            self.image_label.pack(expand=True)

        self.root.update()
        self.flash_id = self.root.after(50, self.flash_screen)
        
        # Через 5 секунд — ложное закрытие / черный экран ловушки
        self.root.after(5000, self.fake_minimize)

    def fake_minimize(self):
        pygame.mixer.music.stop()
        if hasattr(self, 'flash_id'):
            self.root.after_cancel(self.flash_id)
            
        self.clear_window()
        
        # Окно остается на весь экран, но черным, удерживая фокус
        self.root.configure(bg="black")
        self.root.attributes('-fullscreen', True)
        self.root.focus_force()
        
        self.dummy_label = tk.Label(self.root, text="", bg="black")
        self.dummy_label.pack(fill="both", expand=True)

        self.waiting_for_second_jumpscare = True
        
        
        self.root.bind("<Key>", self.trigger_second_jumpscare)

    def trigger_second_jumpscare(self, event):
        if self.waiting_for_second_jumpscare:
            self.waiting_for_second_jumpscare = False
            
            # Снимаем перехват клавиш
            self.root.unbind("<Key>")
            
            self.clear_window()
            
            screen_width = self.root.winfo_screenwidth()
            screen_height = self.root.winfo_screenheight()
            
            # Врубаем ВТОРОЙ скримак
            if os.path.exists("scream2.mp3"):
                pygame.mixer.music.load("scream2.mp3")
                pygame.mixer.music.set_volume(1.0)
                pygame.mixer.music.play()
                
            # ВТОРАЯ анимация
            try:
                gif_img = Image.open("scary2.gif")
                self.gif_frames = []
                
                for frame in ImageSequence.Iterator(gif_img):
                    resized_frame = frame.resize((screen_width, screen_height), Image.Resampling.LANCZOS)
                    self.gif_frames.append(ImageTk.PhotoImage(resized_frame))
                
                self.gif_index = 0
                self.image_label = tk.Label(self.root, image=self.gif_frames, bg="black")
                self.image_label.pack(fill="both", expand=True)
                
                self.animate_gif()
                
            except Exception as e:
                self.image_label = tk.Label(self.root, text="ТЫ НЕ СБЕЖИШЬ", font=("Courier", 80, "bold"), fg="red", bg="black")
                self.image_label.pack(expand=True)
                self.flash_screen()
                
            self.root.update()
            

    def animate_gif(self):
        if self.gif_frames:
            self.gif_index = (self.gif_index + 1) % len(self.gif_frames)
            self.image_label.configure(image=self.gif_frames[self.gif_index])
            self.root.after(30, self.animate_gif)

    def flash_screen(self):
        colors = ["black", "darkred", "red", "#111111", "white"]
        random_color = random.choice(colors)
        
        self.root.configure(bg=random_color)
        self.image_label.configure(bg=random_color)
        
        if isinstance(self.image_label, tk.Label) and not self.gif_frames:
            self.image_label.configure(fg=random.choice(["red", "black", "white"]))

        self.flash_id = self.root.after(50, self.flash_screen)

    def on_closing(self):
        if self.allow_exit:
            pygame.mixer.music.stop()
            self.root.destroy()
        else:
            pass

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    game = GoogleHorrorGame(root)
    root.mainloop()

