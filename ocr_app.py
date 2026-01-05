import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import pytesseract
import cv2
import os

# ===== PATH TESSERACT (SESUIKAN JIKA PERLU) =====
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

class OCRApp:
    def __init__(self, root):
        self.root = root
        self.root.title("APLIKASI PENGENALAN TULISAN (OCR)")
        self.root.geometry("900x500")
        self.root.configure(bg="#f5f5f5")

        self.image_path = None

        # ===== JUDUL =====
        title = tk.Label(
            root,
            text="APLIKASI PENGENALAN TULISAN (OCR)",
            font=("Arial", 16, "bold"),
            bg="#f5f5f5",
            fg="#333"
        )
        title.pack(pady=10)

        # ===== FRAME UTAMA =====
        main_frame = tk.Frame(root, bg="#f5f5f5")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # ===== FRAME KIRI =====
        left_frame = tk.Frame(
            main_frame,
            bg="#e3f2fd",
            bd=2,
            relief="ridge",
            width=400
        )
        left_frame.pack(side=tk.LEFT, padx=10, pady=10, fill=tk.Y)

        # ===== TOMBOL =====
        btn_open = tk.Button(
            left_frame,
            text="Buka Citra",
            font=("Arial", 10, "bold"),
            bg="#1976D2",
            fg="white",
            width=15,
            command=self.open_image
        )
        btn_open.pack(pady=10)

        btn_ocr = tk.Button(
            left_frame,
            text="OCR",
            font=("Arial", 10, "bold"),
            bg="#388E3C",
            fg="white",
            width=15,
            command=self.do_ocr
        )
        btn_ocr.pack(pady=5)

        # ===== LABEL GAMBAR =====
        self.image_label = tk.Label(
            left_frame,
            width=350,
            height=350,
            bg="white",
            relief="solid",
            bd=2
        )
        self.image_label.pack(pady=15)

        # ===== FRAME KANAN =====
        right_frame = tk.Frame(
            main_frame,
            bg="#ffffff",
            bd=2,
            relief="ridge"
        )
        right_frame.pack(side=tk.RIGHT, padx=10, pady=10, fill=tk.BOTH, expand=True)

        lbl_text = tk.Label(
            right_frame,
            text="Hasil OCR",
            font=("Arial", 12, "bold"),
            bg="#ffffff"
        )
        lbl_text.pack(pady=5)

        # ===== TEXT AREA =====
        self.text_area = tk.Text(
            right_frame,
            font=("Consolas", 10),
            wrap=tk.WORD
        )
        self.text_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

    # ===== FUNGSI BUKA GAMBAR =====
    def open_image(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Image Files", "*.jpg *.png *.bmp")]
        )

        if not file_path:
            return

        self.image_path = file_path

        img = Image.open(file_path)
        img = img.resize((350, 350))
        self.tk_img = ImageTk.PhotoImage(img)

        self.image_label.config(image=self.tk_img)
        self.image_label.image = self.tk_img

    # ===== FUNGSI OCR =====
    def do_ocr(self):
        if not self.image_path:
            messagebox.showwarning(
                "Peringatan",
                "Silakan load gambar terlebih dahulu"
            )
            return

        img = cv2.imread(self.image_path)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        result = pytesseract.image_to_string(gray, lang="eng")

        self.text_area.delete(1.0, tk.END)
        self.text_area.insert(tk.END, result)


# ===== MAIN =====
if __name__ == "__main__":
    root = tk.Tk()
    app = OCRApp(root)
    root.mainloop()
