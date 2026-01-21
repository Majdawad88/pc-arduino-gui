#git clone https://github.com/Majdawad88/pc-arduino-gui.git

import serial
import tkinter as tk
from threading import Thread
from PIL import Image, ImageTk  # Required for handling PNG/JPG

# Setup Serial - Update 'COM16' as needed
try:
    arduino = serial.Serial('COM16', 9600, timeout=0.1)
except:
    print("Could not connect to Arduino. Check COM port.", flush=True)

class ArduinoGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("NJIT Arduino Control")
        self.state = True 

        # --- Logo Implementation ---
        try:
            # Open and resize the image if necessary
            img = Image.open("njit_logo.png")
            img = img.resize((150, 75)) # Adjust size as needed
            self.photo = ImageTk.PhotoImage(img)
            
            # Place logo in a label
            self.logo_label = tk.Label(root, image=self.photo)
            self.logo_label.pack(pady=10)
        except Exception as e:
            print(f"Error loading image: {e}")
            tk.Label(root, text="NJIT LOGO MISSING").pack()

        # --- The Toggle Button ---
        self.btn = tk.Button(root, text="LED ON", bg="green", fg="white", 
                             font=('Arial', 20, 'bold'), width=15, height=3,
                             command=self.send_command)
        self.btn.pack(pady=20, padx=20)

        # Start listening thread
        self.listen_thread = Thread(target=self.listen_to_arduino, daemon=True)
        self.listen_thread.start()

    def send_command(self):
        if self.state:
            arduino.write(b'0')
        else:
            arduino.write(b'1')

    def listen_to_arduino(self):
        while True:
            if arduino.in_waiting > 0:
                msg = arduino.readline().decode('utf-8').strip().lower()
                if msg == "led on":
                    self.update_button(True)
                elif msg == "led off":
                    self.update_button(False)

    def update_button(self, is_on):
        self.state = is_on
        if is_on:
            self.btn.config(text="LED ON", bg="green")
        else:
            self.btn.config(text="LED OFF", bg="red")

if __name__ == "__main__":
    root = tk.Tk()
    app = ArduinoGUI(root)
    root.mainloop()
