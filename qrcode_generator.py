import os
import sys
import qrcode
import tkinter as tk
from tkinter import messagebox, filedialog
from PIL import Image, ImageTk


class QRCodeGeneratorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Gerador de QR Code")
        self.resizable(False, False)

        self.url_label = tk.Label(self, text="URL:")
        self.url_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")

        self.url_entry = tk.Entry(self, width=50)
        self.url_entry.grid(row=0, column=1, padx=10, pady=10)

        self.generate_button = tk.Button(self, text="Gerar QR Code", command=self.generate_qr)
        self.generate_button.grid(row=1, column=0, columnspan=2, padx=10, pady=10)

        self.preview_label = tk.Label(self, text="Preview:")
        self.preview_label.grid(row=2, column=0, padx=10, pady=(10, 0), sticky="nw")

        self.image_label = tk.Label(self)
        self.image_label.grid(row=2, column=1, padx=10, pady=(10, 10))

        self.generated_image = None

    def generate_qr(self):
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showwarning("Atenção", "Informe uma URL antes de gerar o QR Code.")
            return

        try:
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_H,
                box_size=10,
                border=4,
            )
            qr.add_data(url)
            qr.make(fit=True)

            img = qr.make_image(fill_color="black", back_color="white").convert("RGB")
            self.generated_image = img

            self.show_preview(img)
            self.save_image(img)
        except Exception as err:
            messagebox.showerror("Erro", f"Falha ao gerar o QR Code:\n{err}")

    def show_preview(self, img):
        preview_size = (240, 240)
        preview_image = img.resize(preview_size, Image.Resampling.LANCZOS)
        self.photo_image = ImageTk.PhotoImage(preview_image)
        self.image_label.config(image=self.photo_image)

    def save_image(self, img):
        default_name = "qrcode.png"
        initial_dir = os.path.expanduser("~")
        save_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG Image", "*.png")],
            initialdir=initial_dir,
            initialfile=default_name,
            title="Salvar QR Code como..."
        )

        if save_path:
            try:
                img.save(save_path)
                messagebox.showinfo("Salvo", f"QR Code salvo em:\n{save_path}")
            except Exception as err:
                messagebox.showerror("Erro", f"Não foi possível salvar a imagem:\n{err}")


def main():
    app = QRCodeGeneratorApp()
    app.mainloop()


if __name__ == "__main__":
    main()
