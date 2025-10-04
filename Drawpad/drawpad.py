import tkinter as tk
from tkinter import colorchooser, filedialog, messagebox
from PIL import Image, ImageDraw
import datetime

class DrawingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Drawing & Signature Pad")
        self.root.geometry("900x700")
        
        # Drawing settings
        self.pen_color = "black"
        self.pen_width = 2
        self.old_x = None
        self.old_y = None
        
        # Create PIL Image for saving
        self.image = Image.new("RGB", (800, 600), "white")
        self.draw = ImageDraw.Draw(self.image)
        
        # Create toolbar
        toolbar = tk.Frame(self.root, bg="#f0f0f0", height=60)
        toolbar.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)
        
        # Clear button
        clear_btn = tk.Button(toolbar, text="Clear Canvas", command=self.clear_canvas,
                             bg="#ff6b6b", fg="white", font=("Arial", 10, "bold"),
                             padx=10, pady=5)
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        # Color picker button
        color_btn = tk.Button(toolbar, text="Choose Color", command=self.choose_color,
                             bg="#4ecdc4", fg="white", font=("Arial", 10, "bold"),
                             padx=10, pady=5)
        color_btn.pack(side=tk.LEFT, padx=5)
        
        # Pen width label and scale
        tk.Label(toolbar, text="Pen Width:", bg="#f0f0f0", font=("Arial", 10)).pack(side=tk.LEFT, padx=5)
        self.width_scale = tk.Scale(toolbar, from_=1, to=20, orient=tk.HORIZONTAL,
                                    command=self.change_width, bg="#f0f0f0")
        self.width_scale.set(2)
        self.width_scale.pack(side=tk.LEFT, padx=5)
        
        # Save button
        save_btn = tk.Button(toolbar, text="Save as PNG", command=self.save_image,
                            bg="#51cf66", fg="white", font=("Arial", 10, "bold"),
                            padx=10, pady=5)
        save_btn.pack(side=tk.RIGHT, padx=5)
        
        # Create canvas
        canvas_frame = tk.Frame(self.root, bg="white")
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.canvas = tk.Canvas(canvas_frame, bg="white", cursor="crosshair")
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # Bind mouse events
        self.canvas.bind("<Button-1>", self.start_draw)
        self.canvas.bind("<B1-Motion>", self.draw_line)
        self.canvas.bind("<ButtonRelease-1>", self.reset)
        
    def start_draw(self, event):
        self.old_x = event.x
        self.old_y = event.y
        
    def draw_line(self, event):
        if self.old_x and self.old_y:
            # Draw on canvas
            self.canvas.create_line(self.old_x, self.old_y, event.x, event.y,
                                   fill=self.pen_color, width=self.pen_width,
                                   capstyle=tk.ROUND, smooth=True)
            
            # Draw on PIL image
            self.draw.line([self.old_x, self.old_y, event.x, event.y],
                          fill=self.pen_color, width=self.pen_width)
            
            self.old_x = event.x
            self.old_y = event.y
            
    def reset(self, event):
        self.old_x = None
        self.old_y = None
        
    def clear_canvas(self):
        self.canvas.delete("all")
        # Reset PIL image
        self.image = Image.new("RGB", (800, 600), "white")
        self.draw = ImageDraw.Draw(self.image)
        
    def choose_color(self):
        color = colorchooser.askcolor(title="Choose pen color")
        if color[1]:
            self.pen_color = color[1]
            
    def change_width(self, value):
        self.pen_width = int(value)
        
    def save_image(self):
        # Get canvas dimensions
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        
        # Resize image to match actual canvas size
        resized_image = self.image.resize((canvas_width, canvas_height), Image.LANCZOS)
        
        # Open file dialog
        filename = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("All files", "*.*")],
            initialfile=f"drawing_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        )
        
        if filename:
            try:
                resized_image.save(filename)
                messagebox.showinfo("Success", f"Image saved successfully!\n{filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save image:\n{str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = DrawingApp(root)
    root.mainloop()