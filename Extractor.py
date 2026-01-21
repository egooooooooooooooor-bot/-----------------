import cv2
import os
import threading
from tkinter import Tk, Button, Entry, Label, filedialog, messagebox, simpledialog
from pathlib import Path

class StoryboardApp:
    def __init__(self, master):
        self.master = master
        master.title("Раскадровка видео")
        master.geometry("500x200")

        # Переменные
        self.video_path = None

        # UI компоненты
        Label(master, text="Выберите видеофайл:").grid(row=0, column=0, padx=10, pady=10, sticky='w')
        self.entry_video = Entry(master, width=40)
        self.entry_video.grid(row=0, column=1, padx=10, pady=10)
        Button(master, text="Обзор", command=self.select_video).grid(row=0, column=2, padx=10, pady=10)

        Label(master, text="Интервал кадров:").grid(row=1, column=0, padx=10, pady=10, sticky='w')
        self.entry_interval = Entry(master, width=10)
        self.entry_interval.insert(0, "10")  # значение по умолчанию
        self.entry_interval.grid(row=1, column=1, padx=10, pady=10, sticky='w')

        self.button_start = Button(master, text="Начать раскадровку", command=self.start_thread)
        self.button_start.grid(row=2, column=0, columnspan=3, pady=20)

        self.status_label = Label(master, text="Статус: готово")
        self.status_label.grid(row=3, column=0, columnspan=3, pady=5)

    def select_video(self):
        path = filedialog.askopenfilename(title="Выберите видео",
                                          filetypes=[("Видео", "*.mp4 *.avi *.mov *.mkv")])
        if path:
            self.video_path = path
            self.entry_video.delete(0, 'end')
            self.entry_video.insert(0, path)

    def start_thread(self):
        # Запускаем обработку в отдельном потоке, чтобы GUI не завис
        threading.Thread(target=self.run_process).start()

    def run_process(self):
        try:
            self.status_label.config(text="Статус: обработка...")
            video_path = self.entry_video.get()
            interval = int(self.entry_interval.get())

            if not Path(video_path).is_file():
                messagebox.showerror("Ошибка", "Некорректный путь к видео.")
                self.status_label.config(text="Статус: готово")
                return

            # Создаем папку для кадров
            save_dir = Path(__file__).parent / "Кадры"
            save_dir.mkdir(exist_ok=True)

            cap = cv2.VideoCapture(video_path)
            if not cap.isOpened():
                messagebox.showerror("Ошибка", "Не удалось открыть видео.")
                self.status_label.config(text="Статус: готово")
                return

            basename = Path(video_path).stem
            count = 0
            saved_count = 0

            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                if count % interval == 0:
                    filename = save_dir / f"{basename}_frame_{count}.png"
                    cv2.imwrite(str(filename), frame)
                    saved_count += 1
                count += 1
            cap.release()
            self.status_label.config(text=f"Готово! Сохранено {saved_count} кадров.")
            messagebox.showinfo("Завершено", f"Извлечено {saved_count} кадров в папку: {save_dir}")

        except Exception as e:
            messagebox.showerror("Ошибка", str(e))
            self.status_label.config(text="Статус: готово")


if __name__ == "__main__":
    root = Tk()
    app = StoryboardApp(root)
    root.mainloop()