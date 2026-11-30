# Designed with https://visualtkinter.com - paste this file into File > Import there to edit it visually
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox


THEME_BG = "#E8F1F5"
THEME_FG = "#1a1a1a"
THEME_ACCENT = "#2a7de1"
THEME_ACCENT_FG = "#ffffff"
THEME_FIELD_BG = "#ffffff"
THEME_FONT = ("Helvetica", 10)


def apply_theme(root):
    """Apply the project theme as defaults; per-widget options override these."""
    root.configure(bg=THEME_BG)
    root.option_add("*background", THEME_BG)
    root.option_add("*foreground", THEME_FG)
    root.option_add("*font", THEME_FONT)
    root.option_add("*Entry.background", THEME_FIELD_BG)
    root.option_add("*Text.background", THEME_FIELD_BG)
    root.option_add("*Listbox.background", THEME_FIELD_BG)
    root.option_add("*Button.background", THEME_ACCENT)
    root.option_add("*Button.foreground", THEME_ACCENT_FG)
    style = ttk.Style(root)
    try:
        style.theme_use("clam")
    except tk.TclError:
        pass
    style.configure(".", background=THEME_BG, foreground=THEME_FG, fieldbackground=THEME_FIELD_BG, font=THEME_FONT)


class Bmi:
    def __init__(self, root):
        self.root = root
        root.title("Bmi 건강관리프로그램")
        root.geometry("800x1280")
        root.update_idletasks()
        root.geometry(
            f"+{(root.winfo_screenwidth() - 800) // 2}"
            f"+{(root.winfo_screenheight() - 1280) // 2}"
        )
        apply_theme(root)

        self.scrollbar1 = tk.Scrollbar(root, orient="vertical")
        self.scrollbar1.place(x=520, y=30, width=20, height=1220)

        self.Bmi_list = ttk.Treeview(root, columns=("col1", "col2", "col3", "col4", "col5", "col6", "col7", "col8"), show="headings")
        self.Bmi_list.heading("col1", text="ID")
        self.Bmi_list.heading("col2", text="이름")
        self.Bmi_list.heading("col3", text="출생년도")
        self.Bmi_list.heading("col4", text="성별")
        self.Bmi_list.heading("col5", text="키(cm)")
        self.Bmi_list.heading("col6", text="몸무게(kg)")
        self.Bmi_list.heading("col7", text="BMI")
        self.Bmi_list.heading("col8", text="판정")
        self.Bmi_list.place(x=10, y=30, width=510, height=1220)

        self.Input = tk.Button(root, text="입력", command=self.on_Input, fg="#263D49", bg="#FFFFFF", font=("Helvetica", 13))
        self.Input.place(x=620, y=30, width=140, height=50)

        self.Edit = tk.Button(root, text="수정", command=self.on_Edit, fg="#263D49", bg="#FFFFFF", font=("Helvetica", 13))
        self.Edit.place(x=620, y=110, width=140, height=50)

        self.Elimination = tk.Button(root, text="삭제", command=self.on_Elimination, fg="#263D49", bg="#FFFFFF", font=("Helvetica", 13))
        self.Elimination.place(x=620, y=190, width=140, height=50)

        self.Stats = tk.Button(root, text="통계", command=self.on_Stats, fg="#263D49", bg="#FFFFFF", font=("Helvetica", 13))
        self.Stats.place(x=620, y=270, width=140, height=50)

        self.Save = tk.Button(root, text="저장", command=self.on_Save, fg="#263D49", bg="#FFFFFF", font=("Helvetica", 13))
        self.Save.place(x=620, y=350, width=140, height=50)

    def open_form_2(self):
        return Form2(self.root)

    def on_Input(self):
        messagebox.showinfo("Message", "Hello!")

    def on_Edit(self):
        pass

    def on_Elimination(self):
        pass

    def on_Stats(self):
        pass

    def on_Save(self):
        pass

    def load_Bmi_list(self, rows):
        """Populate the table — pass any iterable of row tuples/lists."""
        self.Bmi_list.delete(*self.Bmi_list.get_children())
        for values in rows:
            self.Bmi_list.insert("", "end", values=values)


class Form2:
    def __init__(self, master):
        root = tk.Toplevel(master)
        self.root = root
        root.title("Form 2")
        root.geometry("520x380")
        apply_theme(root)


if __name__ == "__main__":
    root = tk.Tk()
    app = Bmi(root)
    root.mainloop()
