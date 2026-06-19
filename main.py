import tkinter as tk
from tkinter import filedialog
from pathlib import Path

def detect_language(exe_path):
    try:
        with open(exe_path, "rb") as f:
            data = f.read(20_000_000)
        lower = data.lower()

        if b"UnityPlayer" in data or b"UnityEngine" in data:
            return "Unity Engine (C#)"
        elif b"Godot" in data:
            return "Godot (GDScript)"
        elif b"PyInstaller" in data or b"MEIPASS" in data or b"pyi_" in data:
            return "Python"
        elif b".NET" in data and (b"CLR" in data or b"mscoree" in lower):
            return ".NET (C# / VB.NET / F# / Boo)"
        elif b"golang" in lower or b"Go build" in data:
            return "Go (Golang)"
        elif b"rust" in lower or b"__rust_" in lower:
            return "Rust"
        elif b"java" in lower or b"jvm" in lower or b"kotlin" in lower:
            return "Java / Kotlin"
        elif b"Delphi" in data or b"Borland" in data:
            return "Delphi (Object Pascal)"
        elif b"flutter" in lower and b"dart" in lower:
            return "Dart (Flutter)"
        elif b"swift" in lower:
            return "Swift / Objective-C"
        else:
            return "Native (C / C++ / Assembly)"

    except Exception as e:
        return f"Error: {e}"


class EXEDetector:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("App Spy v0.5")
        self.root.geometry("448x431")
        self.root.resizable(False, False)
        self.root.configure(bg="#2b579a")

        self.setup_ui()

    def setup_ui(self):
        
        self.drop_frame = tk.Frame(self.root, bg="#1e4d8c", width=300, height=220, relief="solid", bd=2)
        self.drop_frame.pack(pady=30, padx=18)
        self.drop_frame.pack_propagate(False)

       
        cloud = tk.Label(self.drop_frame, text="☁", font=("Arial", 50), bg="#1e4d8c", fg="white")
        cloud.pack(pady=(30, 5))

        tk.Label(self.drop_frame, text="Drag & Drop to Upload File", 
                 bg="#1e4d8c", fg="white", font=("Arial", 10)).pack()

        tk.Label(self.drop_frame, text="OR", 
                 bg="#1e4d8c", fg="white", font=("Arial", 9)).pack(pady=5)

        
        browse_btn = tk.Button(self.drop_frame, text="Browse File", font=("Arial", 9),
                               bg="white", fg="#1e4d8c", relief="flat", padx=15, pady=5,
                               command=self.choose_file)
        browse_btn.pack()

        
        self.drop_frame.bind("<Button-1>", lambda e: self.choose_file())

        
        self.result = tk.Label(self.root, text="Select or drop an .exe file", 
                               bg="#2b579a", fg="white", font=("Arial", 10), wraplength=300, justify="center")
        self.result.pack(pady=10)

    def choose_file(self):
        path = filedialog.askopenfilename(
            filetypes=[("EXE Files", "*.exe"), ("All Files", "*.*")]
        )
        if path:
            self.analyze(path)

    def analyze(self, filepath):
        result = detect_language(filepath)
        filename = Path(filepath).name
        
        self.result.config(
            text=f"File: {filename}\n\nDetected:\n{result}",
            fg="#00ff88"
        )


if __name__ == "__main__":
    app = EXEDetector()
    app.root.mainloop()
