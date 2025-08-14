import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import random
import os
import pygame

class FuturePartnerGUI:
    def __init__(self, windows):
        self.windows = windows

        # Init pygame mixer for sounds
        pygame.mixer.init()

        # Window setup
        window_width = 900
        window_height = 700
        self.windows.geometry(f"{window_width}x{window_height}")
        self.windows.title("Future Partner Predictor")
        self.windows.resizable(True, True)

        font_title_size = 30
        font_label_size = 20
        font_entry_size = 20
        image_size = 220
        wrap_width = window_width - 150
        padding_large = 30
        padding_medium = 20
        padding_small = 12

        # Load background image
        try:
            bg_img = Image.open("background.png").resize((window_width, window_height), Image.LANCZOS)
            self.bg_image = ImageTk.PhotoImage(bg_img)
            self.bg_label = tk.Label(windows, image=self.bg_image)
            self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except:
            print("No background.png found, running without background")
            self.bg_image = None

        # Title
        self.label_title = tk.Label(
            windows,
            text="🔮 Future Partner Predictor 🔮",
            font=("Arial", font_title_size, "bold"),
            bg="#ffffff" if self.bg_image else None
        )
        self.label_title.pack(pady=padding_large)

        # Name entry
        self.label_name = tk.Label(windows, text="Enter your name:", font=("Arial", font_label_size),
                            bg="#ffffff" if self.bg_image else None)
        self.label_name.pack()
        self.entry_name = tk.Entry(windows, font=("Arial", font_entry_size))
        self.entry_name.pack(pady=padding_small)

        # Predict button
        self.predict_button = tk.Button(
            windows,
            text="Predict",
            font=("Arial", font_entry_size),
            command=self.start_prediction
        )
        self.predict_button.pack(pady=padding_medium)

        # Frame for images
        self.image_frame = tk.Frame(windows, bg="#ffffff" if self.bg_image else None)
        self.image_frame.pack(pady=padding_medium)

        # Load boy face (static)
        try:
            male_img = Image.open("face1.png").resize((image_size, image_size), Image.LANCZOS)
            self.male_face = ImageTk.PhotoImage(male_img)
        except Exception as e:
            messagebox.showerror("Image Error", f"Error loading face1.png: {e}")
            self.male_face = None

        self.boy_label = tk.Label(self.image_frame, image=self.male_face)
        self.boy_label.grid(row=0, column=0, padx=20)

        # Partner names
        self.partner_names = [
            "Noelle Silva", "Charmy Pappitson", "Mimosa Vermillion",
            "Nobara Kugisaki", "Maki Zenin", "Shoko Ieiri",
            "Nezuko Kamado", "Kanao Tsuyuri", "Shinobu Kocho", "Mitsuri Kanroji",
            "Hinata Hyuga", "Sakura Haruno", "Tsunade Senju", "Ino Yamanaka",
            "Temari", "Kushina Uzumaki", "Sarada Uchiha", "Makio",
            "Rika Orimoto", "Yuki Tsukumo"
        ]

        # Lowercase filenames
        self.partner_first_names = [
            "noelle", "charmy", "mimosa",
            "nobara", "maki", "shoko",
            "nezuko", "kanao", "shinobu", "mitsuri",
            "hinata", "sakura", "tsunade", "ino",
            "temari", "kushina", "sarada", "makio",
            "rika", "yuki"
        ]

        # Load girl faces
        self.girl_faces = []
        missing_files = []
        for first_name in self.partner_first_names:
            filename = first_name + ".png"
            if os.path.exists(filename):
                try:
                    img = Image.open(filename).resize((image_size, image_size), Image.LANCZOS)
                    self.girl_faces.append(ImageTk.PhotoImage(img))
                except:
                    missing_files.append(filename)
            else:
                missing_files.append(filename)

        if missing_files:
            messagebox.showwarning("Image Warning", f"Missing images: {', '.join(missing_files)}")

        if not self.girl_faces:
            messagebox.showerror("Image Error", "No girl images found.")
            self.windows.destroy()
            return

        self.girl_label = tk.Label(self.image_frame)
        self.girl_label.grid(row=0, column=1, padx=20)

        self.result_label = tk.Label(
            windows,
            text="",
            font=("Arial", font_label_size),
            wraplength=wrap_width,
            justify="center",
            bg="#ffffff" if self.bg_image else None
        )
        self.result_label.pack(pady=padding_medium)

        self.blinking = False

    def start_prediction(self):
        name = self.entry_name.get().strip()
        if not name:
            messagebox.showwarning("Input Error", "Please enter your name!")
            return

        if self.male_face is None or not self.girl_faces:
            messagebox.showerror("Image Error", "Missing required images.")
            return

        self.predict_button.config(state="disabled")
        self.result_label.config(text="")

        self.blinking = True

        # Play blink sound loop
        try:
            pygame.mixer.music.load("blink.mp3")
            pygame.mixer.music.play(-1)
        except:
            print("Could not play blink.mp3")

        self.windows.after(0, self.blink_girl_face)
        self.windows.after(15000, lambda: self.stop_blink_and_choose_partner(name))

    def blink_girl_face(self):
        if not self.blinking:
            return
        chosen_face = random.choice(self.girl_faces)
        self.girl_label.config(image=chosen_face)
        self.windows.after(500, self.blink_girl_face)

    def stop_blink_and_choose_partner(self, name):
        self.blinking = False

        idx = random.randint(0, len(self.girl_faces) - 1)
        self.girl_label.config(image=self.girl_faces[idx])

        # Stop blink sound
        pygame.mixer.music.stop()

        # Play result sound
        try:
            sound = pygame.mixer.Sound("result.mp3")
            sound.play()
        except:
            print("Could not play result.mp3")

        compatibility = random.randint(70, 100)
        self.show_result(name, self.partner_names[idx], compatibility)
        self.predict_button.config(state="normal")

    def show_result(self, name, partner, compatibility):
        self.result_label.config(
            text=(
                f"{name}, your future partner is:\n\n"
                f"💖 {partner} 💖\n\n"
                f"Compatibility: {compatibility}%\n\n"
                "🌟 Destiny awaits! 🌟"
            )
        )

if __name__ == "__main__":
    windows = tk.Tk()
    app = FuturePartnerGUI(windows)
    windows.mainloop()
