import tkinter as tk
from tkinter import filedialog, ttk
import zipfile
import os
import img2pdf
from PIL import Image
import tempfile
import threading
from pathlib import Path

class CBZConverterGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("CBZ to PDF Converter")
        self.root.geometry("600x400")
        
        # Variables
        self.selected_files = []
        self.output_directory = ""
        self.current_file = tk.StringVar(value="No file selected")
        self.progress = tk.DoubleVar(value=0)
        self.is_converting = False
        
        # Create GUI elements
        self.create_widgets()
        
    def create_widgets(self):
        # File selection
        select_frame = ttk.LabelFrame(self.root, text="File Selection", padding=10)
        select_frame.pack(fill="x", padx=10, pady=5)
        
        ttk.Button(select_frame, text="Select CBZ Files", command=self.select_files).pack(side="left", padx=5)
        ttk.Button(select_frame, text="Select Output Directory", command=self.select_output_dir).pack(side="left", padx=5)
        
        # Status frame
        status_frame = ttk.LabelFrame(self.root, text="Status", padding=10)
        status_frame.pack(fill="x", padx=10, pady=5)
        
        ttk.Label(status_frame, textvariable=self.current_file, wraplength=550).pack(fill="x")
        
        # Progress bar
        self.progress_bar = ttk.Progressbar(
            status_frame, 
            variable=self.progress,
            maximum=100,
            mode='determinate'
        )
        self.progress_bar.pack(fill="x", pady=5)
        
        # File list
        list_frame = ttk.LabelFrame(self.root, text="Selected Files", padding=10)
        list_frame.pack(fill="both", expand=True, padx=10, pady=5)
        
        # Scrollbar and Listbox
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side="right", fill="y")
        
        self.file_listbox = tk.Listbox(list_frame)
        self.file_listbox.pack(fill="both", expand=True)
        
        self.file_listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.file_listbox.yview)
        
        # Convert button
        self.convert_button = ttk.Button(
            self.root,
            text="Convert",
            command=self.start_conversion,
            state="disabled"
        )
        self.convert_button.pack(pady=10)
        
    def select_files(self):
        files = filedialog.askopenfilenames(
            filetypes=[("CBZ files", "*.cbz")],
            title="Select CBZ Files"
        )
        if files:
            self.selected_files = list(files)
            self.file_listbox.delete(0, tk.END)
            for file in self.selected_files:
                self.file_listbox.insert(tk.END, os.path.basename(file))
            self.update_convert_button()
            
    def select_output_dir(self):
        directory = filedialog.askdirectory(title="Select Output Directory")
        if directory:
            self.output_directory = directory
            self.update_convert_button()
            
    def update_convert_button(self):
        if self.selected_files and self.output_directory and not self.is_converting:
            self.convert_button.config(state="normal")
        else:
            self.convert_button.config(state="disabled")
            
    def start_conversion(self):
        self.is_converting = True
        self.convert_button.config(state="disabled")
        conversion_thread = threading.Thread(target=self.convert_files)
        conversion_thread.start()
        
    def convert_files(self):
        total_files = len(self.selected_files)
        
        for index, cbz_file in enumerate(self.selected_files):
            try:
                # Update status
                file_name = os.path.basename(cbz_file)
                self.current_file.set(f"Converting: {file_name}")
                self.progress.set((index / total_files) * 100)
                self.root.update_idletasks()
                
                # Create temp directory for extraction
                with tempfile.TemporaryDirectory() as temp_dir:
                    # Extract CBZ
                    with zipfile.ZipFile(cbz_file, 'r') as zip_ref:
                        zip_ref.extractall(temp_dir)
                    
                    # Get all images in order
                    images = []
                    for ext in ('*.jpg', '*.jpeg', '*.png'):
                        images.extend(sorted(Path(temp_dir).glob(ext)))
                    
                    # Convert images to PDF
                    output_pdf = os.path.join(
                        self.output_directory,
                        f"{os.path.splitext(file_name)[0]}.pdf"
                    )
                    
                    # Convert images to PDF-compatible format if necessary
                    pdf_images = []
                    for img_path in images:
                        with Image.open(img_path) as img:
                            if img.mode in ('RGBA', 'LA'):
                                # Convert transparent images to RGB with white background
                                background = Image.new('RGB', img.size, 'white')
                                background.paste(img, mask=img.split()[-1])
                                img = background
                            if img.mode != 'RGB':
                                img = img.convert('RGB')
                            with tempfile.NamedTemporaryFile(suffix='.jpg', delete=False) as tmp:
                                img.save(tmp.name, 'JPEG')
                                pdf_images.append(tmp.name)
                    
                    # Create PDF
                    with open(output_pdf, "wb") as f:
                        f.write(img2pdf.convert(pdf_images))
                    
                    # Clean up temporary jpg files
                    for tmp_file in pdf_images:
                        os.unlink(tmp_file)
                
            except Exception as e:
                self.current_file.set(f"Error converting {file_name}: {str(e)}")
                continue
        
        # Update final status
        self.current_file.set("Conversion complete!")
        self.progress.set(100)
        self.is_converting = False
        self.update_convert_button()

def main():
    root = tk.Tk()
    app = CBZConverterGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
