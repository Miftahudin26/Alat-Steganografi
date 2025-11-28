import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from lsb_stego import encode_lsb, decode_lsb
import os

class StegoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("LSB Steganography Tool")
        self.root.geometry("600x450")
        
        # Style
        style = ttk.Style()
        style.theme_use('clam')
        
        # Tabs
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(pady=10, expand=True, fill="both")
        
        self.tab_hide = ttk.Frame(self.notebook)
        self.tab_read = ttk.Frame(self.notebook)
        
        self.notebook.add(self.tab_hide, text="Hide Message")
        self.notebook.add(self.tab_read, text="Read Message")
        
        self.setup_hide_tab()
        self.setup_read_tab()

    def setup_hide_tab(self):
        frame = ttk.Frame(self.tab_hide, padding=20)
        frame.pack(fill="both", expand=True)
        
        # Image Selection
        lbl_img = ttk.Label(frame, text="Select Cover Image (PNG/BMP):")
        lbl_img.pack(anchor="w", pady=(0, 5))
        
        self.hide_img_path = tk.StringVar()
        entry_img = ttk.Entry(frame, textvariable=self.hide_img_path, width=50)
        entry_img.pack(side="left", fill="x", expand=True)
        
        btn_browse = ttk.Button(frame, text="Browse", command=self.browse_hide_image)
        btn_browse.pack(side="right", padx=(5, 0))
        
        # Spacer
        ttk.Frame(frame).pack(pady=10) # Just a spacer hack since pack is linear
        
        # Message Input
        lbl_msg = ttk.Label(frame, text="Enter Secret Message:")
        lbl_msg.pack(anchor="w", pady=(10, 5))
        
        self.txt_message = tk.Text(frame, height=10)
        self.txt_message.pack(fill="both", expand=True)
        
        # Hide Button
        btn_hide = ttk.Button(frame, text="Hide Message & Save", command=self.hide_message)
        btn_hide.pack(pady=20)

    def setup_read_tab(self):
        frame = ttk.Frame(self.tab_read, padding=20)
        frame.pack(fill="both", expand=True)
        
        # Image Selection
        lbl_img = ttk.Label(frame, text="Select Stego Image:")
        lbl_img.pack(anchor="w", pady=(0, 5))
        
        self.read_img_path = tk.StringVar()
        entry_img = ttk.Entry(frame, textvariable=self.read_img_path, width=50)
        entry_img.pack(side="left", fill="x", expand=True)
        
        btn_browse = ttk.Button(frame, text="Browse", command=self.browse_read_image)
        btn_browse.pack(side="right", padx=(5, 0))
        
        # Read Button
        btn_read = ttk.Button(frame, text="Read Message", command=self.read_message)
        btn_read.pack(pady=20)
        
        # Output Area
        lbl_out = ttk.Label(frame, text="Extracted Message:")
        lbl_out.pack(anchor="w", pady=(0, 5))
        
        self.txt_output = tk.Text(frame, height=10, state="disabled")
        self.txt_output.pack(fill="both", expand=True)

    def browse_hide_image(self):
        filename = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.bmp")])
        if filename:
            self.hide_img_path.set(filename)

    def browse_read_image(self):
        filename = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.bmp")])
        if filename:
            self.read_img_path.set(filename)

    def hide_message(self):
        img_path = self.hide_img_path.get()
        message = self.txt_message.get("1.0", "end-1c")
        
        if not img_path:
            messagebox.showerror("Error", "Please select an image.")
            return
        if not message:
            messagebox.showerror("Error", "Please enter a message.")
            return
            
        output_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG Image", "*.png"), ("BMP Image", "*.bmp")])
        if output_path:
            try:
                encode_lsb(img_path, message, output_path)
                messagebox.showinfo("Success", f"Message hidden successfully!\nSaved to: {output_path}")
            except Exception as e:
                messagebox.showerror("Error", str(e))

    def read_message(self):
        img_path = self.read_img_path.get()
        
        if not img_path:
            messagebox.showerror("Error", "Please select an image.")
            return
            
        try:
            message = decode_lsb(img_path)
            self.txt_output.config(state="normal")
            self.txt_output.delete("1.0", "end")
            self.txt_output.insert("1.0", message)
            self.txt_output.config(state="disabled")
        except Exception as e:
            messagebox.showerror("Error", str(e))

if __name__ == "__main__":
    root = tk.Tk()
    app = StegoApp(root)
    root.mainloop()
