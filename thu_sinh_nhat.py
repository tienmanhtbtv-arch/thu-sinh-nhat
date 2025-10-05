import tkinter as tk
import time

# Tạo cửa sổ
root = tk.Tk()
root.title("Thư Sinh Nhật 🎉")
root.geometry("700x400")
root.config(bg="#ffd6e7")  # nền hồng nhẹ

# Tiêu đề thư
title = tk.Label(root, text="💌 Thư Sinh Nhật 💌", 
                 font=("Comic Sans MS", 24, "bold"), 
                 fg="#ff4fa3", bg="#ffd6e7")
title.pack(pady=30)

# Khung chứa nội dung
text_label = tk.Label(root, text="", 
                      font=("Comic Sans MS", 16), 
                      fg="#ff69b4", bg="#ffd6e7", wraplength=600, justify="center")
text_label.pack(pady=20)

# Nội dung thư
message = "Chúc bà sinh nhật vui vẻ nhaa, tuổi mới cutee và xinh hơn, bớt lười và cười nhiều hơn 💖"

# Hàm để hiện chữ dần dần
def show_text():
    text_label.config(text="")
    for i in range(len(message) + 1):
        text_label.config(text=message[:i])
        root.update()
        time.sleep(0.07)  # tốc độ xuất hiện chữ

# Nút mở thư
btn = tk.Button(root, text="💌 Mở Thư 💌", 
                font=("Comic Sans MS", 14, "bold"),
                fg="white", bg="#ff4fa3", activebackground="#ff85b3",
                command=show_text)
btn.pack(pady=20)

root.mainloop()
