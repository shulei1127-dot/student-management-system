import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

class Student:
    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.scores = {}

    def add_score(self, subject, score):
        self.scores[subject] = score

    def get_average(self):
        if not self.scores:
            return 0
        return sum(self.scores.values()) / len(self.scores)

class StudentManager:
    def __init__(self, data_file="students.json"):
        self.data_file = data_file
        self.students = {}
        self.load_data()

    def load_data(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                for id, student_data in data.items():
                    student = Student(id, student_data['name'])
                    student.scores = student_data['scores']
                    self.students[id] = student

    def save_data(self):
        data = {}
        for id, student in self.students.items():
            data[id] = {
                'name': student.name,
                'scores': student.scores
            }
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def add_student(self, id, name):
        self.students[id] = Student(id, name)

    def get_student(self, id):
        return self.students.get(id)

    def list_students(self):
        return self.students.values()

class StudentManagerGUI(StudentManager):
    def __init__(self, master):
        super().__init__()
        self.master = master
        master.title("学生成绩管理系统")
        master.geometry("800x600")
        
        # 主窗口布局将在下一步实现
        self.setup_ui()

    def setup_ui(self):
        # 主窗口布局
        main_frame = ttk.Frame(self.master, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 左侧功能按钮区
        button_frame = ttk.Frame(main_frame, padding="10")
        button_frame.pack(side=tk.LEFT, fill=tk.Y)
        
        # 添加功能按钮
        ttk.Button(button_frame, text="添加学生", command=self.show_add_student_dialog, width=15).pack(pady=5)
        ttk.Button(button_frame, text="添加成绩", command=self.show_add_score_dialog, width=15).pack(pady=5)
        ttk.Button(button_frame, text="刷新列表", command=self.refresh_student_list, width=15).pack(pady=5)
        ttk.Button(button_frame, text="退出系统", command=self.master.quit, width=15).pack(pady=5)
        
        # 右侧信息展示区
        info_frame = ttk.Frame(main_frame, padding="10")
        info_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # 学生信息表格
        self.tree = ttk.Treeview(info_frame, columns=("id", "name", "average"), show="headings")
        self.tree.heading("id", text="学号")
        self.tree.heading("name", text="姓名")
        self.tree.heading("average", text="平均分")
        self.tree.column("id", width=100)
        self.tree.column("name", width=150)
        self.tree.column("average", width=100)
        self.tree.pack(fill=tk.BOTH, expand=True)
        
        # 初始加载学生列表
        self.refresh_student_list()

    def refresh_student_list(self):
        """刷新学生列表显示"""
        # 清空现有数据
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # 加载所有学生数据
        for student in self.list_students():
            avg_score = student.get_average()
            self.tree.insert("", tk.END, values=(
                student.id,
                student.name,
                f"{avg_score:.2f}" if avg_score > 0 else "暂无"
            ))

    def show_add_student_dialog(self):
        """显示添加学生对话框"""
        dialog = tk.Toplevel(self.master)
        dialog.title("添加学生")
        dialog.geometry("300x150")
        dialog.resizable(False, False)
        
        # 学号输入
        ttk.Label(dialog, text="学号:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.E)
        id_entry = ttk.Entry(dialog)
        id_entry.grid(row=0, column=1, padx=5, pady=5, sticky=tk.W)
        
        # 姓名输入
        ttk.Label(dialog, text="姓名:").grid(row=1, column=0, padx=5, pady=5, sticky=tk.E)
        name_entry = ttk.Entry(dialog)
        name_entry.grid(row=1, column=1, padx=5, pady=5, sticky=tk.W)
        
        # 添加按钮
        def add_student():
            id = id_entry.get().strip()
            name = name_entry.get().strip()
            
            if not id or not name:
                messagebox.showerror("错误", "学号和姓名不能为空")
                return
                
            if self.get_student(id):
                messagebox.showerror("错误", "该学号已存在")
                return
                
            self.add_student(id, name)
            self.save_data()
            self.refresh_student_list()
            dialog.destroy()
            messagebox.showinfo("成功", "学生添加成功")
            
        ttk.Button(dialog, text="添加", command=add_student).grid(row=2, column=0, columnspan=2, pady=10)

    def show_add_score_dialog(self):
        """显示添加成绩对话框"""
        dialog = tk.Toplevel(self.master)
        dialog.title("添加成绩")
        dialog.geometry("300x200")
        dialog.resizable(False, False)
        
        # 学生选择
        ttk.Label(dialog, text="学号:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.E)
        id_entry = ttk.Entry(dialog)
        id_entry.grid(row=0, column=1, padx=5, pady=5, sticky=tk.W)
        
        # 科目输入
        ttk.Label(dialog, text="科目:").grid(row=1, column=0, padx=5, pady=5, sticky=tk.E)
        subject_entry = ttk.Entry(dialog)
        subject_entry.grid(row=1, column=1, padx=5, pady=5, sticky=tk.W)
        
        # 成绩输入
        ttk.Label(dialog, text="成绩:").grid(row=2, column=0, padx=5, pady=5, sticky=tk.E)
        score_entry = ttk.Entry(dialog)
        score_entry.grid(row=2, column=1, padx=5, pady=5, sticky=tk.W)
        
        # 添加按钮
        def add_score():
            id = id_entry.get().strip()
            subject = subject_entry.get().strip()
            score = score_entry.get().strip()
            
            if not id or not subject or not score:
                messagebox.showerror("错误", "所有字段不能为空")
                return
                
            try:
                score = float(score)
                if score < 0 or score > 100:
                    raise ValueError
            except ValueError:
                messagebox.showerror("错误", "请输入0-100之间的有效成绩")
                return
                
            student = self.get_student(id)
            if not student:
                messagebox.showerror("错误", "该学号不存在")
                return
                
            student.add_score(subject, score)
            self.save_data()
            self.refresh_student_list()
            dialog.destroy()
            messagebox.showinfo("成功", "成绩添加成功")
            
        ttk.Button(dialog, text="添加", command=add_score).grid(row=3, column=0, columnspan=2, pady=10)

def main():
    root = tk.Tk()
    app = StudentManagerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()