import tkinter as tk

import random
import time
import threading
import pyautogui

class AutoRefreshApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Auto Refresh Tool")
        self.root.geometry("400x250")
        self.root.resizable(False, False)

        self.is_running = False
        self.thread = None

        # Create GUI elements
        self.setup_gui()

    def setup_gui(self):
        # Title label
        title_label = tk.Label(
            self.root,
            text="Keyboard Refresh Automation",
            font=("Arial", 14, "bold")
        )
        title_label.pack(pady=20)

        # Frame for interval input
        input_frame = tk.Frame(self.root)
        input_frame.pack(pady=10)

        interval_label = tk.Label(
            input_frame,
            text="Time Interval (minutes):",
            font=("Arial", 11)
        )
        interval_label.pack(side=tk.LEFT, padx=5)

        self.interval_entry = tk.Entry(input_frame, width=10, font=("Arial", 11))
        self.interval_entry.insert(0, "5")
        self.interval_entry.pack(side=tk.LEFT, padx=5)

        # Start/Stop button
        self.start_button = tk.Button(
            self.root,
            text="START",
            font=("Arial", 16, "bold"),
            bg="#4CAF50",
            fg="white",
            width=15,
            height=2,
            command=self.toggle_automation
        )
        self.start_button.pack(pady=30)

        # Status label
        self.status_label = tk.Label(
            self.root,
            text="Ready",
            font=("Arial", 10),
            fg="gray"
        )
        self.status_label.pack(pady=5)

    def toggle_automation(self):
        if not self.is_running:
            self.start_automation()
        else:
            self.stop_automation()

    def start_automation(self):
        try:
            interval_minutes = float(self.interval_entry.get())
            if interval_minutes <= 0:
                self.status_label.config(text="Please enter a valid positive number", fg="red")
                return
        except ValueError:
            self.status_label.config(text="Please enter a valid number", fg="red")
            return

        self.is_running = True
        self.start_button.config(text="STOP", bg="#f44336")
        self.interval_entry.config(state="disabled")
        self.status_label.config(text="Running...", fg="green")

        # Start the automation in a separate thread
        self.thread = threading.Thread(target=self.automation_loop, args=(interval_minutes,))
        self.thread.daemon = True
        self.thread.start()

    def stop_automation(self):
        self.is_running = False
        self.start_button.config(text="START", bg="#4CAF50")
        self.interval_entry.config(state="normal")
        self.status_label.config(text="Stopped", fg="gray")

    def automation_loop(self, interval_minutes):
        interval_seconds = interval_minutes * 60
        last_refresh_time = time.time()

        while self.is_running:
            # Wait for random time up to 40 seconds
            wait_time = random.uniform(1, 40)
            print(f"Waiting for {wait_time:.2f} seconds before next action.")
            time.sleep(wait_time)

            if not self.is_running:
                break

            # Move mouse to random position (max x=20, max y=20)
            current_x, current_y = pyautogui.position()
            random_x = random.randint(-20, 20)
            random_y = random.randint(-20, 20)
            new_x = current_x + random_x
            new_y = current_y + random_y

            # Ensure coordinates are within screen bounds
            screen_width, screen_height = pyautogui.size()
            new_x = max(0, min(new_x, screen_width - 1))
            new_y = max(0, min(new_y, screen_height - 1))

            pyautogui.moveTo(new_x, new_y, duration=0.2)

            # Check if it's time to press Ctrl+F5
            current_time = time.time()
            if current_time - last_refresh_time >= interval_seconds:
                pyautogui.hotkey('ctrl', 'f5')
                last_refresh_time = current_time

def main():
    root = tk.Tk()
    app = AutoRefreshApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
