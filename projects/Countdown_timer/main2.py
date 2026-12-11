import tkinter as tk
from tkinter import messagebox


class CountdownTimer:
    def __init__(self, root):
        self.root = root
        self.root.title("Colorful Countdown Timer")
        self.root.geometry("520x430")
        self.root.resizable(False, False)
        self.root.configure(bg="#151B3D")

        self.total_seconds = 0
        self.remaining_seconds = 0
        self.running = False
        self.job = None

        title = tk.Label(
            root,
            text="COUNTDOWN TIMER",
            font=("Arial", 22, "bold"),
            fg="#FFFFFF",
            bg="#151B3D",
        )
        title.pack(pady=(25, 12))

        card = tk.Frame(root, bg="#252E63", padx=25, pady=20)
        card.pack(fill="x", padx=35)

        self.time_label = tk.Label(
            card,
            text="00:00",
            font=("Arial", 56, "bold"),
            fg="#63E6BE",
            bg="#252E63",
        )
        self.time_label.pack(pady=(0, 14))

        self.progress = tk.Canvas(
            card,
            height=12,
            bg="#151B3D",
            highlightthickness=0,
        )
        self.progress.pack(fill="x")
        self.progress_rect = self.progress.create_rectangle(
            0, 0, 0, 12, fill="#FF8A65", width=0
        )

        input_frame = tk.Frame(root, bg="#151B3D")
        input_frame.pack(pady=18)

        tk.Label(
            input_frame,
            text="Seconds:",
            font=("Arial", 12, "bold"),
            fg="#FFFFFF",
            bg="#151B3D",
        ).grid(row=0, column=0, padx=(0, 8))

        self.seconds_entry = tk.Entry(
            input_frame,
            width=10,
            font=("Arial", 13),
            justify="center",
        )
        self.seconds_entry.grid(row=0, column=1)
        self.seconds_entry.bind("<Return>", lambda event: self.start())

        preset_frame = tk.Frame(root, bg="#151B3D")
        preset_frame.pack()

        for text, seconds, color in (
            ("30 sec", 30, "#FF6B6B"),
            ("1 min", 60, "#FFA94D"),
            ("5 min", 300, "#4DABF7"),
        ):
            tk.Button(
                preset_frame,
                text=text,
                command=lambda value=seconds: self.set_seconds(value),
                width=8,
                font=("Arial", 11, "bold"),
                fg="#FFFFFF",
                bg=color,
                activeforeground="#FFFFFF",
                relief="flat",
                cursor="hand2",
            ).pack(side="left", padx=7)

        button_frame = tk.Frame(root, bg="#151B3D")
        button_frame.pack(pady=22)

        self.start_button = tk.Button(
            button_frame,
            text="START",
            command=self.start,
            width=9,
            font=("Arial", 12, "bold"),
            fg="#FFFFFF",
            bg="#20C997",
            activebackground="#12A47A",
            relief="flat",
            cursor="hand2",
        )
        self.start_button.pack(side="left", padx=7)

        self.pause_button = tk.Button(
            button_frame,
            text="PAUSE",
            command=self.pause,
            width=9,
            font=("Arial", 12, "bold"),
            fg="#FFFFFF",
            bg="#845EF7",
            activebackground="#6741C7",
            relief="flat",
            cursor="hand2",
            state="disabled",
        )
        self.pause_button.pack(side="left", padx=7)

        tk.Button(
            button_frame,
            text="RESET",
            command=self.reset,
            width=9,
            font=("Arial", 12, "bold"),
            fg="#FFFFFF",
            bg="#FF6B6B",
            activebackground="#D94F4F",
            relief="flat",
            cursor="hand2",
        ).pack(side="left", padx=7)

        self.status_label = tk.Label(
            root,
            text="Enter seconds or choose a preset",
            font=("Arial", 11),
            fg="#ADB5BD",
            bg="#151B3D",
        )
        self.status_label.pack()

    def set_seconds(self, seconds):
        if self.job is not None:
            self.root.after_cancel(self.job)
            self.job = None

        self.seconds_entry.delete(0, tk.END)
        self.seconds_entry.insert(0, str(seconds))
        self.remaining_seconds = seconds
        self.total_seconds = seconds
        self.running = False
        self.start_button.config(text="START", state="normal")
        self.pause_button.config(state="disabled")
        self.update_display()
        self.status_label.config(
            text="Ready!",
            fg="#63E6BE",
        )

    def start(self):
        if self.running:
            return

        if self.remaining_seconds == 0:
            try:
                seconds = int(self.seconds_entry.get())
                if seconds <= 0:
                    raise ValueError
            except ValueError:
                messagebox.showwarning(
                    "Invalid time",
                    "Please enter a whole number greater than zero.",
                )
                return

            self.total_seconds = seconds
            self.remaining_seconds = seconds

        self.running = True
        self.start_button.config(text="START", state="disabled")
        self.pause_button.config(state="normal")
        self.status_label.config(text="Timer is running...", fg="#63E6BE")
        self.tick()

    def tick(self):
        if not self.running:
            return

        self.update_display()

        if self.remaining_seconds <= 0:
            self.running = False
            self.start_button.config(state="normal")
            self.pause_button.config(state="disabled")
            self.status_label.config(text="Timer completed!", fg="#FFA94D")
            messagebox.showinfo("Timer", "Timer completed!")
            return

        self.remaining_seconds -= 1
        self.job = self.root.after(1000, self.tick)

    def pause(self):
        if self.running:
            self.running = False
            if self.job is not None:
                self.root.after_cancel(self.job)
            self.start_button.config(text="RESUME", state="normal")
            self.pause_button.config(state="disabled")
            self.status_label.config(text="Timer paused", fg="#FFA94D")

    def reset(self):
        if self.job is not None:
            self.root.after_cancel(self.job)

        self.running = False
        self.total_seconds = 0
        self.remaining_seconds = 0
        self.job = None
        self.seconds_entry.delete(0, tk.END)
        self.start_button.config(text="START", state="normal")
        self.pause_button.config(state="disabled")
        self.time_label.config(text="00:00", fg="#63E6BE")
        self.progress.coords(self.progress_rect, 0, 0, 0, 12)
        self.status_label.config(
            text="Enter seconds or choose a preset",
            fg="#ADB5BD",
        )

    def update_display(self):
        minutes, seconds = divmod(self.remaining_seconds, 60)
        self.time_label.config(text="{:02d}:{:02d}".format(minutes, seconds))

        if self.total_seconds > 0:
            progress = self.remaining_seconds / self.total_seconds
            width = self.progress.winfo_width() * progress
            self.progress.coords(self.progress_rect, 0, 0, width, 12)


if __name__ == "__main__":
    root = tk.Tk()
    CountdownTimer(root)
    root.mainloop()
