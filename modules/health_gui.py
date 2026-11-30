
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import os


# ==========================================
# 1. 디자인 설정
# ==========================================

THEME_BG = "#E8F1F5"
THEME_FG = "#1a1a1a"
THEME_ACCENT = "#2a7de1"
THEME_ACCENT_FG = "#ffffff"
THEME_FIELD_BG = "#ffffff"
THEME_FONT = ("Helvetica", 10)


def apply_theme(root):

    root.configure(bg=THEME_BG)

    style = ttk.Style(root)
    style.theme_use("clam")

    style.configure(
        ".",
        background=THEME_BG,
        foreground=THEME_FG,
        font=THEME_FONT
    )

    # 기능 버튼
    style.configure(
        "Accent.TButton",
        background=THEME_ACCENT,
        foreground=THEME_ACCENT_FG,
        font=("Helvetica", 11, "bold"),
        padding=12
    )

    style.map(
        "Accent.TButton",
        background=[("active", "#1d65bd")]
    )

    # 검색창 - 버튼과 높이를 맞추기 위한 스타일
    style.configure(
        "Search.TEntry",
        fieldbackground=THEME_FIELD_BG,
        font=("Helvetica", 11),
        padding=12
    )

    # 일반 입력창
    style.configure(
        "TEntry",
        fieldbackground=THEME_FIELD_BG,
        padding=8
    )

    # 목록
    style.configure(
        "Treeview",
        background=THEME_FIELD_BG,
        foreground=THEME_FG,
        fieldbackground=THEME_FIELD_BG,
        rowheight=38,
        font=THEME_FONT
    )

    style.configure(
        "Treeview.Heading",
        background="#D2E3ED",
        foreground=THEME_FG,
        font=("Helvetica", 10, "bold"),
        padding=8
    )

    style.map(
        "Treeview",
        background=[("selected", THEME_ACCENT)],
        foreground=[("selected", THEME_ACCENT_FG)]
    )


# ==========================================
# 2. BMI GUI 클래스
# ==========================================

class Bmi:

    def __init__(self, root, manager):

        self.root = root
        self.manager = manager

        # --------------------------
        # 기본 창 설정
        # --------------------------

        root.title("BMI 건강관리 프로그램")

        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()

        window_width = min(800, screen_width - 40)
        window_height = min(1280, screen_height - 100)

        x = max(0, (screen_width - window_width) // 2)
        y = 30

        root.geometry(
            f"{window_width}x{window_height}+{x}+{y}"
        )

        root.minsize(
            min(650, window_width),
            min(520, window_height)
        )

        root.resizable(True, True)

        apply_theme(root)

        # --------------------------
        # 전체 프레임
        # --------------------------

        self.main_frame = tk.Frame(
            root,
            bg=THEME_BG
        )

        self.main_frame.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=15
        )

        # --------------------------
        # 제목
        # --------------------------

        tk.Label(
            self.main_frame,
            text="BMI 건강관리 프로그램",
            font=("Helvetica", 20, "bold"),
            bg=THEME_BG,
            fg=THEME_FG
        ).pack(pady=(5, 20))

        # --------------------------
        # 왼쪽 리스트 + 오른쪽 버튼
        # --------------------------

        self.content_frame = tk.Frame(
            self.main_frame,
            bg=THEME_BG
        )

        self.content_frame.pack(
            fill="both",
            expand=True
        )

        # ==================================
        # 왼쪽 영역
        # ==================================

        self.table_frame = tk.Frame(
            self.content_frame,
            bg=THEME_BG
        )

        self.table_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 12)
        )

        # --------------------------
        # 검색 영역
        # --------------------------

        self.search_frame = tk.Frame(
            self.table_frame,
            bg=THEME_BG
        )

        self.search_frame.pack(
            fill="x",
            pady=(0, 10)
        )

        self.search_entry = ttk.Entry(
            self.search_frame,
            style="Search.TEntry"
        )

        self.search_entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 5)
        )

        self.search_entry.bind(
            "<Return>",
            lambda event: self.on_Search()
        )

        ttk.Button(
            self.search_frame,
            text="검색",
            command=self.on_Search,
            style="Accent.TButton"
        ).pack(
            side="left",
            padx=3
        )

        ttk.Button(
            self.search_frame,
            text="전체 보기",
            command=self.on_ShowAll,
            style="Accent.TButton"
        ).pack(
            side="left",
            padx=3
        )

        # --------------------------
        # 리스트 영역
        # --------------------------

        self.list_frame = tk.Frame(
            self.table_frame,
            bg=THEME_BG
        )

        self.list_frame.pack(
            fill="both",
            expand=True
        )

        columns = (
            "id",
            "name",
            "birth_year",
            "gender",
            "height",
            "weight",
            "bmi",
            "status"
        )

        self.Bmi_list = ttk.Treeview(
            self.list_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        headings = {
            "id": "ID",
            "name": "이름",
            "birth_year": "출생연도",
            "gender": "성별",
            "height": "키(cm)",
            "weight": "몸무게(kg)",
            "bmi": "BMI",
            "status": "판정"
        }

        widths = {
            "id": 75,
            "name": 75,
            "birth_year": 75,
            "gender": 55,
            "height": 65,
            "weight": 75,
            "bmi": 65,
            "status": 90
        }

        for column in columns:

            self.Bmi_list.heading(
                column,
                text=headings[column]
            )

            self.Bmi_list.column(
                column,
                width=widths[column],
                minwidth=50,
                anchor="center"
            )

        # 세로 스크롤바
        self.scrollbar_y = ttk.Scrollbar(
            self.list_frame,
            orient="vertical",
            command=self.Bmi_list.yview
        )

        # 가로 스크롤바
        self.scrollbar_x = ttk.Scrollbar(
            self.list_frame,
            orient="horizontal",
            command=self.Bmi_list.xview
        )

        self.Bmi_list.configure(
            yscrollcommand=self.scrollbar_y.set,
            xscrollcommand=self.scrollbar_x.set
        )

        self.Bmi_list.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        self.scrollbar_y.grid(
            row=0,
            column=1,
            sticky="ns"
        )

        self.scrollbar_x.grid(
            row=1,
            column=0,
            sticky="ew"
        )

        self.list_frame.rowconfigure(0, weight=1)
        self.list_frame.columnconfigure(0, weight=1)

        # 목록을 다시 클릭하면 선택 해제
        self.Bmi_list.bind(
            "<Button-1>",
            self.toggle_selection,
            add="+"
        )

        # ==================================
        # 오른쪽 버튼 영역
        # ==================================

        self.button_frame = tk.Frame(
            self.content_frame,
            bg=THEME_BG,
            width=125
        )

        self.button_frame.pack(
            side="right",
            fill="y"
        )

        self.button_frame.pack_propagate(False)

        buttons = [
            ("입력", self.on_Input),
            ("수정", self.on_Edit),
            ("삭제", self.on_Elimination),
            ("통계", self.on_Stats),
            ("저장", self.on_Save),
            ("불러오기", self.on_Load)
        ]

        for text, command in buttons:

            ttk.Button(
                self.button_frame,
                text=text,
                command=command,
                style="Accent.TButton"
            ).pack(
                fill="x",
                pady=7
            )

        self.refresh_table()

    # ======================================
    # 3. 목록 선택 및 선택 해제
    # ======================================

    def toggle_selection(self, event):

        row = self.Bmi_list.identify_row(event.y)

        if not row:
            return

        selected = self.Bmi_list.selection()

        if row in selected:

            self.root.after_idle(
                lambda: self.Bmi_list.selection_remove(row)
            )

    # ======================================
    # 4. 리스트 갱신
    # ======================================

    def refresh_table(self, records=None):

        if records is None:
            records = self.manager.get_records()

        self.Bmi_list.delete(
            *self.Bmi_list.get_children()
        )

        for record in records:

            values = (
                record["id"],
                record["name"],
                record["birth_year"],
                record["gender"],
                record["height"],
                record["weight"],
                record["bmi"],
                record["status"]
            )

            self.Bmi_list.insert(
                "",
                "end",
                values=values
            )

    # ======================================
    # 5. 전체 보기
    # ======================================

    def on_ShowAll(self):

        self.search_entry.delete(0, "end")

        self.refresh_table()

    # ======================================
    # 6. 입력 및 수정 창
    # ======================================

    
    
    def open_record_form(self, mode, record=None):

        window = tk.Toplevel(self.root)

        if mode == "add":
            window.title("건강정보 입력")
        else:
            window.title("건강정보 수정")

        window.geometry("420x420")
        window.resizable(False, False)

        window.configure(bg=THEME_BG)
        window.transient(self.root)
        window.grab_set()

        # 전체 입력 영역
        form_frame = tk.Frame(
            window,
            bg=THEME_BG
        )

        form_frame.place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        # 기존 데이터 불러오기
        if mode == "edit" and record is not None:
            name_value = record["name"]
            birth_value = record["birth_year"]
            gender_value = record["gender"]
            height_value = record["height"]
            weight_value = record["weight"]

        else:
            name_value = ""
            birth_value = ""
            gender_value = ""
            height_value = ""
            weight_value = ""

        # 제목
        title_text = "건강정보 입력" if mode == "add" else "건강정보 수정"

        tk.Label(
            form_frame,
            text=title_text,
            font=("Helvetica", 16, "bold"),
            bg=THEME_BG,
            fg=THEME_FG
        ).grid(
            row=0,
            column=0,
            columnspan=2,
            pady=(0, 15)
        )

        # 입력창 생성 함수
        def create_input(label_text, row, default_value=""):

            tk.Label(
                form_frame,
                text=label_text,
                font=THEME_FONT,
                width=10,
                anchor="center",
                bg=THEME_BG,
                fg=THEME_FG
            ).grid(
                row=row,
                column=0,
                padx=8,
                pady=7
            )

            entry = ttk.Entry(
                form_frame,
                width=20,
                justify="center"
            )

            entry.grid(
                row=row,
                column=1,
                padx=8,
                pady=7,
                ipady=3
            )

            entry.insert(0, str(default_value))

            return entry

        # 이름
        name_entry = create_input(
            "이름",
            1,
            name_value
        )

        # 출생연도
        birth_entry = create_input(
            "출생연도",
            2,
            birth_value
        )

        # 성별
        tk.Label(
            form_frame,
            text="성별",
            font=THEME_FONT,
            width=10,
            anchor="center",
            bg=THEME_BG,
            fg=THEME_FG
        ).grid(
            row=3,
            column=0,
            padx=8,
            pady=7
        )

        gender_combo = ttk.Combobox(
            form_frame,
            values=["남성", "여성", "기타"],
            state="readonly",
            width=18,
            justify="center"
        )

        gender_combo.grid(
            row=3,
            column=1,
            padx=8,
            pady=7,
            ipady=3
        )

        if gender_value:
            gender_combo.set(gender_value)

        # 키
        height_entry = create_input(
            "키 (cm)",
            4,
            height_value
        )

        # 몸무게
        weight_entry = create_input(
            "몸무게 (kg)",
            5,
            weight_value
        )

        # 등록 및 수정 기능
        def submit():

            name = name_entry.get()
            birth_year = birth_entry.get()
            gender = gender_combo.get()
            height = height_entry.get()
            weight = weight_entry.get()

            try:

                if mode == "add":

                    self.manager.add_record(
                        name,
                        birth_year,
                        gender,
                        height,
                        weight
                    )

                    messagebox.showinfo(
                        "입력 완료",
                        "건강정보가 등록되었습니다.",
                        parent=window
                    )

                else:

                    self.manager.update_record(
                        record["id"],
                        name=name,
                        birth_year=birth_year,
                        gender=gender,
                        height=height,
                        weight=weight
                    )

                    messagebox.showinfo(
                        "수정 완료",
                        "건강정보가 수정되었습니다.",
                        parent=window
                    )

                window.destroy()
                self.refresh_table()

            except Exception as e:

                messagebox.showerror(
                    "오류",
                    str(e),
                    parent=window
                )

        # 등록 및 수정 버튼
        button_text = "등록하기" if mode == "add" else "수정하기"

        tk.Button(
            form_frame,
            text=button_text,
            font=("Helvetica", 10, "bold"),
            width=16,
            height=1,
            bg=THEME_ACCENT,
            fg=THEME_ACCENT_FG,
            activebackground=THEME_ACCENT,
            command=submit
        ).grid(
            row=6,
            column=0,
            columnspan=2,
            pady=(15, 0)
        )  

    # ======================================
    # 7. 입력
    # ======================================

    def on_Input(self):

        self.open_record_form("add")

    # ======================================
    # 8. 수정
    # ======================================

    def on_Edit(self):

        selected = self.Bmi_list.selection()

        if not selected:

            messagebox.showwarning(
                "선택 오류",
                "수정할 데이터를 선택하세요.",
                parent=self.root
            )

            return

        values = self.Bmi_list.item(
            selected[0],
            "values"
        )

        record = {
            "id": values[0],
            "name": values[1],
            "birth_year": values[2],
            "gender": values[3],
            "height": values[4],
            "weight": values[5]
        }

        self.open_record_form(
            "edit",
            record
        )

    # ======================================
    # 9. 삭제
    # ======================================

    def on_Elimination(self):

        selected = self.Bmi_list.selection()

        if not selected:

            messagebox.showwarning(
                "선택 오류",
                "삭제할 데이터를 선택하세요.",
                parent=self.root
            )

            return

        values = self.Bmi_list.item(
            selected[0],
            "values"
        )

        record_id = values[0]

        answer = messagebox.askyesno(
            "삭제 확인",
            f"{record_id} 데이터를 삭제하시겠습니까?",
            parent=self.root
        )

        if not answer:
            return

        try:

            self.manager.delete_record(record_id)

            self.refresh_table()

            messagebox.showinfo(
                "삭제 완료",
                "건강정보가 삭제되었습니다.",
                parent=self.root
            )

        except Exception as e:

            messagebox.showerror(
                "삭제 오류",
                str(e),
                parent=self.root
            )

    # ======================================
    # 10. 통계 그래프
    # ======================================

    def on_Stats(self):

        stats = self.manager.get_statistics()

        distribution = stats["bmi_distribution"]

        graph_window = tk.Toplevel(self.root)

        graph_window.title("BMI 건강정보 통계")
        graph_window.configure(bg=THEME_BG)
        graph_window.geometry("680x500")
        graph_window.minsize(550, 420)
        graph_window.transient(self.root)

        # 제목
        tk.Label(
            graph_window,
            text="BMI 판정별 인원 통계",
            font=("Helvetica", 18, "bold"),
            bg=THEME_BG,
            fg=THEME_FG
        ).pack(pady=(15, 5))

        # 전체 통계
        summary = (
            f"등록 인원: {stats['total_count']}명     "
            f"평균 키: {stats['average_height']}cm     "
            f"평균 몸무게: {stats['average_weight']}kg     "
            f"평균 BMI: {stats['average_bmi']}"
        )

        tk.Label(
            graph_window,
            text=summary,
            font=("Helvetica", 10),
            bg=THEME_BG,
            fg=THEME_FG
        ).pack(pady=10)

        # 그래프 영역
        canvas = tk.Canvas(
            graph_window,
            bg="#ffffff",
            highlightthickness=0
        )

        canvas.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(5, 20)
        )

        categories = [
            "저체중",
            "정상",
            "과체중",
            "1단계 비만",
            "2단계 비만",
            "3단계 비만"
        ]

        colors = [
            "#8DB9E8",
            "#64B98A",
            "#F2D16B",
            "#F2A65A",
            "#E87979",
            "#B76BC2"
        ]

        counts = [
            distribution.get(category, 0)
            for category in categories
        ]

        def draw_graph(event=None):

            canvas.delete("all")

            width = canvas.winfo_width()
            height = canvas.winfo_height()

            left = 65
            right = width - 25
            top = 35
            bottom = height - 85

            graph_height = bottom - top
            graph_width = right - left

            max_count = max(counts) if counts else 0

            # 그래프 최대값 설정
            max_value = max(1, max_count)

            # 세로축 및 가로축
            canvas.create_line(
                left,
                top,
                left,
                bottom,
                width=2
            )

            canvas.create_line(
                left,
                bottom,
                right,
                bottom,
                width=2
            )

            # 가로 기준선과 숫자
            for i in range(6):

                value = max_value * i / 5

                y = bottom - graph_height * i / 5

                canvas.create_line(
                    left,
                    y,
                    right,
                    y,
                    fill="#dddddd"
                )

                canvas.create_text(
                    left - 20,
                    y,
                    text=str(round(value)),
                    font=("Helvetica", 9)
                )

            # 막대그래프
            bar_count = len(categories)

            slot_width = graph_width / bar_count
            bar_width = slot_width * 0.55

            for i, category in enumerate(categories):

                count = counts[i]

                x_center = left + slot_width * (i + 0.5)

                bar_height = (
                    graph_height * count / max_value
                )

                x1 = x_center - bar_width / 2
                x2 = x_center + bar_width / 2
                y1 = bottom - bar_height

                # 막대
                canvas.create_rectangle(
                    x1,
                    y1,
                    x2,
                    bottom,
                    fill=colors[i],
                    outline=""
                )

                # 인원수
                canvas.create_text(
                    x_center,
                    y1 - 12,
                    text=f"{count}명",
                    font=("Helvetica", 10, "bold")
                )

                # 판정 이름
                canvas.create_text(
                    x_center,
                    bottom + 25,
                    text=category,
                    font=("Helvetica", 8)
                )

            if stats["total_count"] == 0:

                canvas.create_text(
                    width / 2,
                    height / 2,
                    text="등록된 건강정보가 없습니다.",
                    font=("Helvetica", 14),
                    fill="#777777"
                )

        canvas.bind(
            "<Configure>",
            draw_graph
        )

        graph_window.grab_set()

    # ======================================
    # 11. 저장
    # ======================================

    def on_Save(self):

        save_window = tk.Toplevel(self.root)
        save_window.title("파일 형식 선택")
        save_window.geometry("300x400")
        save_window.resizable(False, False)

        save_window.configure(bg=THEME_BG)
        save_window.transient(self.root)
        save_window.grab_set()

        # 제목
        tk.Label(
            save_window,
            text="저장할 파일 형식을 선택하세요.",
            font=("Helvetica", 11, "bold"),
            bg=THEME_BG,
            fg=THEME_FG
        ).pack(pady=15)


        def save_file(fmt):

            file_path = filedialog.asksaveasfilename(
                parent=save_window,
                title="파일 저장",
                defaultextension=f".{fmt}",
                initialfile=f"health_data.{fmt}",
                filetypes=[
                    (f"{fmt.upper()} 파일", f"*.{fmt}")
                ]
            )

            if not file_path:
                return

            try:
                self.manager.save_data(
                    fmt=fmt,
                    file_path=file_path
                )

                messagebox.showinfo(
                    "저장 완료",
                    f"{fmt.upper()} 형식으로 저장했습니다.",
                    parent=save_window
                )

                save_window.destroy()

            except Exception as e:
                messagebox.showerror(
                    "저장 오류",
                    str(e),
                    parent=save_window
                )

        for fmt in ["json", "csv", "txt", "pkl"]:

            tk.Button(
                save_window,
                text=f"{fmt.upper()} 저장",
                width=24,
                height=2,
                font=("Helvetica", 12, "bold"),
                command=lambda f=fmt: save_file(f)
            ).pack(pady=7)

    # ======================================
    # 12. 불러오기 선택 창
    # ======================================

    def on_Load(self):

        load_window = tk.Toplevel(self.root)

        load_window.title("데이터 불러오기")
        load_window.configure(bg=THEME_BG)
        load_window.resizable(False, False)
        load_window.transient(self.root)

        tk.Label(
            load_window,
            text="불러오기 방식을 선택하세요.",
            font=("Helvetica", 12, "bold"),
            bg=THEME_BG,
            fg=THEME_FG
        ).pack(
            pady=20,
            padx=20
        )

        ttk.Button(
            load_window,
            text="기존 데이터 파일 불러오기",
            style="Accent.TButton",
            command=lambda: self.load_existing_data(load_window)
        ).pack(
            fill="x",
            padx=20,
            pady=8
        )

        ttk.Button(
            load_window,
            text="엑셀 파일 가져오기",
            style="Accent.TButton",
            command=lambda: self.load_excel_data(load_window)
        ).pack(
            fill="x",
            padx=20,
            pady=8
        )

        load_window.geometry("330x190")

        load_window.grab_set()

    # ======================================
    # 13. 기존 데이터 파일 불러오기
    # ======================================

    def load_existing_data(self, window):

        file_path = filedialog.askopenfilename(
            parent=window,
            title="불러올 데이터 파일 선택",
            filetypes=[
                ("지원 파일", "*.json *.csv *.txt *.pkl"),
                ("JSON 파일", "*.json"),
                ("CSV 파일", "*.csv"),
                ("TXT 파일", "*.txt"),
                ("PKL 파일", "*.pkl")
            ]
        )

        if not file_path:
            return

        try:

            fmt = os.path.splitext(
                file_path
            )[1].lower().lstrip(".")

            self.manager.load_data(
                fmt=fmt,
                file_path=file_path
            )

            self.refresh_table()

            window.destroy()

            messagebox.showinfo(
                "불러오기 완료",
                "데이터를 불러왔습니다.",
                parent=self.root
            )

        except Exception as e:

            messagebox.showerror(
                "불러오기 오류",
                str(e),
                parent=window
            )

    # ======================================
    # 14. 엑셀 파일 가져오기
    # ======================================

    def load_excel_data(self, window):

        file_path = filedialog.askopenfilename(
            parent=window,
            title="엑셀 파일 선택",
            filetypes=[
                ("Excel 파일", "*.xlsx")
            ]
        )

        if not file_path:
            return

        try:

            result = self.manager.import_excel(file_path)

            self.refresh_table()

            window.destroy()

            messagebox.showinfo(
                "엑셀 가져오기 완료",
                f"추가된 데이터: {result['added']}개\n"
                f"건너뛴 데이터: {result['skipped']}개",
                parent=self.root
            )

        except Exception as e:

            messagebox.showerror(
                "엑셀 가져오기 오류",
                str(e),
                parent=window
            )

    # ======================================
    # 15. 검색
    # ======================================

    def on_Search(self):

        keyword = self.search_entry.get().strip()

        if not keyword:

            messagebox.showwarning(
                "검색 오류",
                "이름 또는 ID를 입력하세요.",
                parent=self.root
            )

            return

        results = self.manager.search_records(keyword)

        self.refresh_table(results)

        if not results:

            messagebox.showinfo(
                "검색 결과",
                "검색 결과가 없습니다.",
                parent=self.root
            )
