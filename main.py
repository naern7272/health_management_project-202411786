import tkinter as tk
from tkinter import messagebox

from modules.health_logic import HealthInfoManager
from modules.health_gui import Bmi


root = tk.Tk()

manager = HealthInfoManager()

try:
    # 마지막으로 저장한 파일 자동 불러오기
    manager.load_data()

except FileNotFoundError:
    pass

except Exception as e:
    messagebox.showerror(
        "데이터 불러오기 오류",
        str(e),
        parent=root
    )

app = Bmi(root, manager)

root.mainloop()