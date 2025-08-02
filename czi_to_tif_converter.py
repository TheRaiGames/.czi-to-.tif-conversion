#!/usr/bin/env python3
"""
CZI to TIF Converter
Converts Carl Zeiss Image (.czi) files to TIFF (.tif) format.
"""

import os
import sys
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path
import traceback

try:
    import czifile
    import tifffile
    import numpy as np
except ImportError as e:
    print(f"Missing required library: {e}")
    print("Please install required packages using: pip install -r requirements.txt")
    input("Press Enter to exit...")
    sys.exit(1)


class CZIConverter:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("CZI to TIF Converter")
        self.root.geometry("600x400")
        self.root.resizable(True, True)
        
        # Variables
        self.input_folder = tk.StringVar()
        self.output_folder = tk.StringVar()
        self.progress_var = tk.DoubleVar()
        self.status_var = tk.StringVar(value="Ready to convert")
        
        self.setup_ui()
        
        # Handle window close button
        self.root.protocol("WM_DELETE_WINDOW", self.exit_application)
        
        # Add keyboard shortcuts
        self.root.bind('<Escape>', lambda e: self.exit_application())
        self.root.bind('<Alt-F4>', lambda e: self.exit_application())
        
    def setup_ui(self):
        """Setup the user interface"""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Input folder selection
        ttk.Label(main_frame, text="Input Folder (CZI files):").grid(row=0, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.input_folder, width=50).grid(row=0, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)
        ttk.Button(main_frame, text="Browse", command=self.select_input_folder).grid(row=0, column=2, padx=5, pady=5)
        
        # Output folder selection
        ttk.Label(main_frame, text="Output Folder (TIF files):").grid(row=1, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.output_folder, width=50).grid(row=1, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)
        ttk.Button(main_frame, text="Browse", command=self.select_output_folder).grid(row=1, column=2, padx=5, pady=5)
        
        # Progress bar
        ttk.Label(main_frame, text="Progress:").grid(row=2, column=0, sticky=tk.W, pady=10)
        progress_frame = ttk.Frame(main_frame)
        progress_frame.grid(row=2, column=1, sticky=(tk.W, tk.E), padx=5, pady=10)
        progress_frame.columnconfigure(0, weight=1)
        
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, maximum=100)
        self.progress_bar.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 5))
        
        self.progress_label = ttk.Label(progress_frame, text="0%")
        self.progress_label.grid(row=0, column=1)
        
        # Status label
        status_label = ttk.Label(main_frame, textvariable=self.status_var)
        status_label.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        
        # Buttons frame
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=4, column=0, columnspan=3, pady=20)
        
        # Convert button
        convert_button = ttk.Button(button_frame, text="Convert CZI to TIF", command=self.convert_files)
        convert_button.grid(row=0, column=0, padx=10)
        
        # Exit button
        exit_button = ttk.Button(button_frame, text="Exit", command=self.exit_application)
        exit_button.grid(row=0, column=1, padx=10)
        
        # Log text area
        ttk.Label(main_frame, text="Log:").grid(row=5, column=0, sticky=tk.W, pady=(10, 0))
        log_frame = ttk.Frame(main_frame)
        log_frame.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        
        self.log_text = tk.Text(log_frame, height=10, width=70)
        scrollbar = ttk.Scrollbar(log_frame, orient=tk.VERTICAL, command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scrollbar.set)
        
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Configure grid weights for log area
        main_frame.rowconfigure(6, weight=1)
        
    def log_message(self, message):
        """Add message to log area"""
        self.log_text.insert(tk.END, f"{message}\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()
        
    def exit_application(self):
        """Exit the application"""
        try:
            self.root.quit()
            self.root.destroy()
        except:
            pass
        
    def select_input_folder(self):
        """Select input folder containing CZI files"""
        folder = filedialog.askdirectory(title="Select folder containing CZI files")
        if folder:
            self.input_folder.set(folder)
            # Auto-suggest output folder
            if not self.output_folder.get():
                output_path = os.path.join(folder, "TIF_Output")
                self.output_folder.set(output_path)
            self.log_message(f"Input folder selected: {folder}")
            
    def select_output_folder(self):
        """Select output folder for TIF files"""
        folder = filedialog.askdirectory(title="Select output folder for TIF files")
        if folder:
            self.output_folder.set(folder)
            self.log_message(f"Output folder selected: {folder}")
            
    def find_czi_files(self, folder_path):
        """Find all CZI files in the given folder"""
        czi_files = []
        folder = Path(folder_path)
        
        for file_path in folder.rglob("*.czi"):
            czi_files.append(file_path)
            
        return czi_files
        
    def convert_czi_to_tif(self, czi_path, output_path):
        """Convert a single CZI file to TIF format"""
        try:
            self.log_message(f"Processing: {czi_path.name}")
            
            # Read CZI file
            with czifile.CziFile(czi_path) as czi:
                # Get image data
                image_data = czi.asarray()
                
                # Handle different CZI structures
                # CZI files can have various dimensions (T, Z, C, Y, X, etc.)
                # We need to squeeze out singleton dimensions and handle multi-dimensional data
                
                # Remove singleton dimensions
                image_data = np.squeeze(image_data)
                
                # Ensure we have at least 2D data
                if image_data.ndim < 2:
                    raise ValueError("Image data must be at least 2D")
                
                # Create output filename
                output_file = output_path / f"{czi_path.stem}.tif"
                
                # Save as TIF
                if image_data.ndim == 2:
                    # Grayscale image
                    tifffile.imwrite(output_file, image_data)
                elif image_data.ndim == 3:
                    # Could be RGB, time series, or Z-stack
                    # Save as multi-page TIFF
                    tifffile.imwrite(output_file, image_data)
                elif image_data.ndim > 3:
                    # High-dimensional data - save as multi-page TIFF
                    # Reshape to combine extra dimensions
                    reshaped_data = image_data.reshape(-1, image_data.shape[-2], image_data.shape[-1])
                    tifffile.imwrite(output_file, reshaped_data)
                
                self.log_message(f"✓ Converted: {czi_path.name} -> {output_file.name}")
                return True
                
        except Exception as e:
            self.log_message(f"✗ Error converting {czi_path.name}: {str(e)}")
            return False
            
    def convert_files(self):
        """Main conversion function"""
        input_path = self.input_folder.get().strip()
        output_path = self.output_folder.get().strip()
        
        # Validate inputs
        if not input_path:
            messagebox.showerror("Error", "Please select an input folder")
            return
            
        if not output_path:
            messagebox.showerror("Error", "Please select an output folder")
            return
            
        if not os.path.exists(input_path):
            messagebox.showerror("Error", "Input folder does not exist")
            return
            
        # Create output directory if it doesn't exist
        output_dir = Path(output_path)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Find CZI files
        self.log_message("Searching for CZI files...")
        czi_files = self.find_czi_files(input_path)
        
        if not czi_files:
            messagebox.showwarning("Warning", "No CZI files found in the selected folder")
            self.log_message("No CZI files found")
            return
            
        self.log_message(f"Found {len(czi_files)} CZI file(s)")
        
        # Reset progress
        self.progress_var.set(0)
        self.progress_label.config(text="0%")
        self.status_var.set("Converting...")
        
        # Convert files
        successful_conversions = 0
        failed_conversions = 0
        
        for i, czi_file in enumerate(czi_files):
            try:
                if self.convert_czi_to_tif(czi_file, output_dir):
                    successful_conversions += 1
                else:
                    failed_conversions += 1
                    
                # Update progress
                progress = ((i + 1) / len(czi_files)) * 100
                self.progress_var.set(progress)
                self.progress_label.config(text=f"{int(progress)}%")
                self.status_var.set(f"Converting... {i + 1}/{len(czi_files)}")
                
            except Exception as e:
                self.log_message(f"✗ Unexpected error with {czi_file.name}: {str(e)}")
                failed_conversions += 1
                
        # Show completion message
        self.progress_var.set(100)
        self.progress_label.config(text="100%")
        self.status_var.set("Conversion complete")
        
        message = f"Conversion complete!\n\nSuccessful: {successful_conversions}\nFailed: {failed_conversions}"
        self.log_message(f"\n{message}")
        
        if failed_conversions == 0:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showwarning("Partial Success", message + "\n\nCheck the log for error details.")
            
    def run(self):
        """Start the application"""
        self.root.mainloop()


def main():
    """Main function"""
    try:
        app = CZIConverter()
        app.run()
    except Exception as e:
        print(f"Error starting application: {e}")
        traceback.print_exc()
        input("Press Enter to exit...")


if __name__ == "__main__":
    main()