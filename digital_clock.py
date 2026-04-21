import tkinter as tk
import time
from datetime import datetime

class DigitalClock:
    def __init__(self, master):
        self.master = master
        self.master.title('Digital Clock')
        self.timezones = {'UTC': 0, 'PST': -7, 'CST': -5, 'EST': -4, 'GMT': 0, 'CET': 1}
        self.labels = {}
        self.create_widgets()
        self.update_clocks()

    def create_widgets(self):
        for tz, offset in self.timezones.items():
            label = tk.Label(self.master, font=('Helvetica', 48), fg='black')
            label.pack()
            self.labels[tz] = label

    def update_clocks(self):
        for tz, offset in self.timezones.items():
            current_time = datetime.utcnow() + timedelta(hours=offset)
            time_str = current_time.strftime('%Y-%m-%d %H:%M:%S')
            self.labels[tz].config(text=f'{tz}: {time_str}')
        self.master.after(1000, self.update_clocks)

if __name__ == '__main__':
    root = tk.Tk()
    clock = DigitalClock(root)
    root.mainloop()