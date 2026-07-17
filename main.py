import os
import tkinter as tk
from tkinter import messagebox, scrolledtext

class AdvancedInternalFileMerger:
    def __init__(self, root):
        self.root = root
        self.root.title("Internal File Merger & Analyzer")
        self.root.geometry("630x550")
        self.root.configure(bg="#f0f4f8")
        
        # --- FILES STORED INSIDE THE CODE ONLY ---
        self.INTERNAL_FILE_1_CONTENT = """Python is an interpreted high-level general-purpose programming language.
Its design philosophy emphasizes code readability with its use of significant indentation.
Its language constructs as well as its object-oriented approach aim to help programmers write clear, logical code."""

        self.INTERNAL_FILE_2_CONTENT = """Tkinter is a Python binding to the Tk GUI toolkit.
It is the standard Python interface to the Tk GUI toolkit, and is Python's de facto standard GUI.
Tkinter is included with standard Linux, Microsoft Windows and macOS installs of Python."""

        # Define file names that will be managed behind the scenes
        self.file1_path = "internal_input1.txt"
        self.file2_path = "internal_input2.txt"
        self.output_filename = "merged_output.txt"
        
        # Automatically generate the embedded files on disk to fulfill activity constraints
        self.setup_internal_files()
        self.create_widgets()

    def setup_internal_files(self):
        """Writes the embedded code strings into physical files automatically."""
        with open(self.file1_path, "w", encoding="utf-8") as f1:
            f1.write(self.INTERNAL_FILE_1_CONTENT.strip())
        with open(self.file2_path, "w", encoding="utf-8") as f2:
            f2.write(self.INTERNAL_FILE_2_CONTENT.strip())

    def create_widgets(self):
        # Title
        title_label = tk.Label(
            self.root, text="Embedded File Merger System", font=("Arial", 16, "bold"), bg="#f0f4f8", fg="#1a365d"
        )
        title_label.pack(pady=15)
        
        # Info Box displaying what files are hardcoded
        info_frame = tk.LabelFrame(self.root, text="Hardcoded Internal Files Detected", bg="#f0f4f8", font=("Arial", 10, "bold"))
        info_frame.pack(fill="x", padx=20, pady=5)
        
        tk.Label(info_frame, text=f"📄 File 1 Virtual Source: '{self.file1_path}'", bg="#f0f4f8", fg="#2b6cb0").pack(anchor="w", padx=10, pady=2)
        tk.Label(info_frame, text=f"📄 File 2 Virtual Source: '{self.file2_path}'", bg="#f0f4f8", fg="#2b6cb0").pack(anchor="w", padx=10, pady=2)

        # Trigger Button
        self.btn_merge = tk.Button(
            self.root, 
            text="Compile, Merge & Process Data", 
            command=self.process_files, 
            bg="#2b6cb0", 
            fg="white", 
            font=("Arial", 11, "bold"),
            pady=8
        )
        self.btn_merge.pack(pady=15)
        
        # Display Box
        lbl_display = tk.Label(self.root, text="Output Terminal / Merged View:", font=("Arial", 10, "bold"), bg="#f0f4f8")
        lbl_display.pack(anchor="w", padx=20)
        
        self.txt_display = scrolledtext.ScrolledText(self.root, width=70, height=14, wrap=tk.WORD, font=("Consolas", 10))
        self.txt_display.pack(padx=20, pady=5)

    def process_files(self):
        # 1. GOAL: Check if the old output file is already present using os.path.exists()
        # 2. GOAL: Use os.remove() to delete it before creating a new one
        if os.path.exists(self.output_filename):
            os.remove(self.output_filename)
            print(f"[Clean-up] Stale '{self.output_filename}' detected and deleted.")
            
        total_words = 0
        merged_content = ""
        
        try:
            # 3. GOAL: Use 'with open() as f' to safely open files automatically
            # Read and process File 1 (Generated from internal string)
            with open(self.file1_path, 'r', encoding='utf-8') as f1:
                for line in f1:
                    merged_content += line
                    # 4. GOAL: Use split() to break a line into words and count them
                    total_words += len(line.split())
            
            if merged_content and not merged_content.endswith('\n'):
                merged_content += '\n\n' # Add separation spacing
                
            # Read and process File 2 (Generated from internal string)
            with open(self.file2_path, 'r', encoding='utf-8') as f2:
                for line in f2:
                    merged_content += line
                    total_words += len(line.split())
            
            # 5. GOAL: Merge content from two different text files into one final file
            with open(self.output_filename, 'w', encoding='utf-8') as f_out:
                f_out.write(merged_content)
                
            # Formatting results
            stats_summary = f"[SUCCESS] Data Processed.\nTotal Word Count: {total_words} words.\nSaved File: {os.path.abspath(self.output_filename)}\n"
            divider = "=" * 60 + "\n"
            full_display_text = f"{stats_summary}{divider}{merged_content}\n{divider}"
            
            # 6. GOAL: Display the merged file content clearly in the console
            print(f"\n{full_display_text}")
            
            # Update GUI window
            self.txt_display.delete("1.0", tk.END)
            self.txt_display.insert(tk.END, full_display_text)
            
            messagebox.showinfo("Done!", "Internal strings successfully compiled, merged, and counted!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Execution failed: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = AdvancedInternalFileMerger(root)
    root.mainloop()