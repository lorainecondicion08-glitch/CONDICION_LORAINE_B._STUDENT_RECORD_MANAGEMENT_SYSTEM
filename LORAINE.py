import tkinter as tk
from tkinter import messagebox
import json

# File to store student records
STUDENT_RECORDS_FILE = "student_records.json"

# Function to load student records from file
def load_student_records():
    try:
        with open(STUDENT_RECORDS_FILE, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

# Function to save student records to file
def save_student_records(records):
    with open(STUDENT_RECORDS_FILE, "w") as file:
        json.dump(records, file)

# =========================
# MAIN WINDOW
# =========================
root = tk.Tk()
root.title("Student Record System")
root.geometry("1000x600")
root.configure(bg="#d9c3f7")

# =========================
# HEADING
# =========================
heading_label = tk.Label(
    root,
    text="STUDENT RECORD SYSTEM",
    font=("Arial", 24, "bold"),
    bg="#d9c3f7",
    fg="#1E90FF"
)
heading_label.pack(pady=(10, 0))

separator = tk.Frame(root, height=2, bg="#4B0082")
separator.pack(fill="x", padx=20, pady=(0, 10))

students = load_student_records()

# =========================
# FRAMES
# =========================
main_frame = tk.Frame(root, bg="#d9c3f7")
main_frame.pack(fill="both", expand=True)

menu_frame = tk.Frame(main_frame, bg="#b57edc", width=220)
menu_frame.pack(side="left", fill="y")

content_frame = tk.Frame(main_frame, bg="#d9c3f7")
content_frame.pack(side="right", fill="both", expand=True)

# =========================
# CLEAR CONTENT FUNCTION
# =========================
def clear_content():
    for widget in content_frame.winfo_children():
        widget.destroy()

# =========================
# ADD STUDENT FUNCTION
# =========================
def show_add_student():
    clear_content()

    form_frame = tk.Frame(content_frame, bg="#d9c3f7")
    form_frame.pack(pady=20)

    tk.Label(
        form_frame,
        text="Add Student Form",
        font=("Arial", 18, "bold"),
        bg="#d9c3f7"
    ).grid(row=0, columnspan=2, pady=15)

    # NAME
    tk.Label(form_frame, text="Name:", bg="#d9c3f7").grid(row=1, column=0)
    entry_name = tk.Entry(form_frame, width=30)
    entry_name.grid(row=1, column=1)

    # SR CODE
    tk.Label(form_frame, text="SR Code:", bg="#d9c3f7").grid(row=2, column=0)
    entry_sr = tk.Entry(form_frame, width=30)
    entry_sr.grid(row=2, column=1)

    # PROGRAM
    tk.Label(form_frame, text="Program:", bg="#d9c3f7").grid(row=3, column=0)
    entry_program = tk.Entry(form_frame, width=30)
    entry_program.grid(row=3, column=1)

    def save_student():
        name = entry_name.get()
        sr_code = entry_sr.get()
        program = entry_program.get()

        if name and sr_code and program:
            # Check for duplicate SR Code
            for student in students:
                if student["sr_code"] == sr_code:
                    messagebox.showerror("Error", "SR Code already exists")
                    return
            students.append({
                "name": name,
                "sr_code": sr_code,
                "program": program,
                "grade": "N/A"
            })
            save_student_records(students)
            messagebox.showinfo("Saved", "Student added!")
            entry_name.delete(0, tk.END)
            entry_sr.delete(0, tk.END)
            entry_program.delete(0, tk.END)
        else:
            messagebox.showwarning("Error", "Fill all fields")

    tk.Button(
        form_frame,
        text="Save",
        command=save_student,
        bg="#6c63ff",
        fg="white",
        width=15
    ).grid(row=4, columnspan=2, pady=10)

# =========================
# VIEW STUDENTS
# =========================
def refresh_student_list():
    global student_list_frame

    if 'student_list_frame' in globals():
        student_list_frame.destroy()

    records_frame = tk.Frame(content_frame, bg="#d9c3f7")
    records_frame.pack(pady=20)

    tk.Label(
        records_frame,
        text="Student Records",
        font=("Arial", 18, "bold"),
        bg="#d9c3f7"
    ).pack(pady=10)

    # SEARCH BAR
    search_frame = tk.Frame(records_frame, bg="#d9c3f7")
    search_frame.pack(pady=5)

    tk.Label(
        search_frame,
        text="Search Program:",
        bg="#d9c3f7",
        font=("Arial", 11, "bold")
    ).pack(side="left", padx=5)

    search_entry = tk.Entry(search_frame, width=25)
    search_entry.pack(side="left", padx=5)

    # TABLE FRAME
    student_list_frame = tk.Frame(records_frame, bg="#d9c3f7")
    student_list_frame.pack()

    headers = ["Name", "SR Code", "Program", "Grade"]

    def display_students(filtered_students):
        for widget in student_list_frame.winfo_children():
            widget.destroy()

        # HEADERS
        for col, text in enumerate(headers):
            tk.Label(
                student_list_frame,
                text=text,
                width=20,
                bg="#b57edc",
                fg="white"
            ).grid(row=0, column=col)

        # DATA
        for i, s in enumerate(filtered_students, start=1):
            tk.Label(
                student_list_frame,
                text=s["name"],
                width=20
            ).grid(row=i, column=0)

            tk.Label(
                student_list_frame,
                text=s["sr_code"],
                width=20
            ).grid(row=i, column=1)

            tk.Label(
                student_list_frame,
                text=s["program"],
                width=20
            ).grid(row=i, column=2)

            tk.Label(
                student_list_frame,
                text=s["grade"],
                width=20
            ).grid(row=i, column=3)

    def search_program():
        keyword = search_entry.get().lower()
        filtered = [
            s for s in students
            if keyword in s["program"].lower()
        ]
        display_students(filtered)

    tk.Button(
        search_frame,
        text="Search",
        command=search_program,
        bg="#6c63ff",
        fg="white"
    ).pack(side="left", padx=5)

    display_students(students)

def show_view_students():
    clear_content()
    refresh_student_list()

# =========================
# ADD GRADE
# =========================
def show_add_grade():
    clear_content()

    frame = tk.Frame(content_frame, bg="#d9c3f7")
    frame.pack(pady=20)

    tk.Label(
        frame,
        text="Add Grade",
        font=("Arial", 18, "bold"),
        bg="#d9c3f7"
    ).grid(row=0, columnspan=2, pady=10)

    # SR CODE
    tk.Label(frame, text="SR Code:", bg="#d9c3f7").grid(row=1, column=0)
    entry_sr_search = tk.Entry(frame)
    entry_sr_search.grid(row=1, column=1)

    # PROGRAM
    tk.Label(frame, text="Program:", bg="#d9c3f7").grid(row=2, column=0)
    entry_program_search = tk.Entry(frame)
    entry_program_search.grid(row=2, column=1)

    subject_frame = tk.Frame(frame, bg="#d9c3f7")
    rows = []

    def load_student():
        sr = entry_sr_search.get()
        program = entry_program_search.get()

        for student in students:
            if student["sr_code"] == sr and student["program"] == program:
                messagebox.showinfo("Found", "Student Found!")
                subject_frame.grid(row=4, columnspan=2, pady=10)

                # HEADERS
                header_frame = tk.Frame(subject_frame, bg="#d9c3f7")
                header_frame.pack(pady=5)

                tk.Label(
                    header_frame,
                    text="Subject",
                    width=20,
                    font=("Arial", 10, "bold"),
                    bg="#b57edc",
                    fg="white"
                ).pack(side="left", padx=5)

                tk.Label(
                    header_frame,
                    text="Grade",
                    width=10,
                    font=("Arial", 10, "bold"),
                    bg="#b57edc",
                    fg="white"
                ).pack(side="left", padx=5)

                add_row()
                return

        messagebox.showerror("Error", "Student not found")

    tk.Button(
        frame,
        text="Enter",
        command=load_student,
        bg="#6c63ff",
        fg="white"
    ).grid(row=3, columnspan=2, pady=10)

    def add_row():
        row = tk.Frame(subject_frame, bg="#d9c3f7")
        row.pack(pady=2)

        sub = tk.Entry(row, width=25)
        sub.pack(side="left", padx=5)

        grade = tk.Entry(row, width=12)
        grade.pack(side="left", padx=5)

        rows.append((sub, grade))

    def save_grades():
        sr = entry_sr_search.get()
        grades = []

        for sub, g in rows:
            if sub.get() and g.get():
                try:
                    value = float(g.get())
                    if value < 0 or value > 100:
                        messagebox.showerror("Error", "Grade must be 0-100")
                        return
                    grades.append(value)
                except:
                    messagebox.showerror("Error", "Invalid grade")
                    return

        if not grades:
            messagebox.showwarning("Empty", "No grades entered")
            return

        avg = round(sum(grades) / len(grades), 2)

        for student in students:
            if student["sr_code"] == sr:
                student["grade"] = avg
        save_student_records(students)
        messagebox.showinfo("Saved", f"Average: {avg}")

    tk.Button(
        frame,
        text="Add Subject",
        command=add_row,
        bg="#b57edc",
        fg="white"
    ).grid(row=5, columnspan=2, pady=5)

    tk.Button(
        frame,
        text="Save Grades",
        command=save_grades,
        bg="#6c63ff",
        fg="white"
    ).grid(row=6, columnspan=2, pady=10)

# =========================
# COMPUTE GRADE
# =========================
def convert_to_scale(avg):
    if avg >= 98:
        return "1.00 (Excellent)"
    elif avg >= 95:
        return "1.25"
    elif avg >= 92:
        return "1.50"
    elif avg >= 89:
        return "1.75"
    elif avg >= 86:
        return "2.00"
    elif avg >= 83:
        return "2.25"
    elif avg >= 80:
        return "2.50"
    elif avg >= 78:
        return "2.75"
    elif avg >= 75:
        return "3.00 (Passing)"
    else:
        return "5.00 (Failed)"

def show_compute_grade():
    clear_content()

    frame = tk.Frame(content_frame, bg="#d9c3f7")
    frame.pack(pady=20)

    tk.Label(
        frame,
        text="Compute Grade",
        font=("Arial", 18, "bold"),
        bg="#d9c3f7"
    ).grid(row=0, columnspan=2, pady=10)

    tk.Label(frame, text="SR Code:", bg="#d9c3f7").grid(row=1, column=0)
    entry_sr = tk.Entry(frame)
    entry_sr.grid(row=1, column=1)

    tk.Label(frame, text="Program:", bg="#d9c3f7").grid(row=2, column=0)
    entry_program = tk.Entry(frame)
    entry_program.grid(row=2, column=1)

    result_frame = tk.Frame(frame, bg="#d9c3f7")

    def compute():
        sr = entry_sr.get()
        program = entry_program.get()

        for student in students:
            if student["sr_code"] == sr and student["program"] == program:
                result_frame.grid(row=4, columnspan=2, pady=10)
                for w in result_frame.winfo_children():
                    w.destroy()

                tk.Label(
                    result_frame,
                    text=f"Name: {student['name']}",
                    font=("Arial", 14, "bold"),
                    bg="#d9c3f7"
                ).pack()

                if student["grade"] == "N/A":
                    tk.Label(
                        result_frame,
                        text="No grades yet",
                        bg="#d9c3f7"
                    ).pack()
                    return

                avg = float(student["grade"])
                equivalent = convert_to_scale(avg)
                status = "PASSED" if avg >= 75 else "FAILED"

                tk.Label(
                    result_frame,
                    text=f"Average: {avg}",
                    bg="#d9c3f7"
                ).pack()

                tk.Label(
                    result_frame,
                    text=f"Equivalent Grade: {equivalent}",
                    font=("Arial", 14, "bold"),
                    fg="#6c63ff",
                    bg="#d9c3f7"
                ).pack()

                tk.Label(
                    result_frame,
                    text=f"Status: {status}",
                    font=("Arial", 14, "bold"),
                    fg="green" if status == "PASSED" else "red",
                    bg="#d9c3f7"
                ).pack()
                return
        messagebox.showerror("Error", "Student not found")

    tk.Button(
        frame,
        text="Compute",
        command=compute,
        bg="#6c63ff",
        fg="white"
    ).grid(row=3, columnspan=2, pady=10)

# =========================
# UPDATE RECORD
# =========================
def show_update_record():
    clear_content()

    update_frame = tk.Frame(content_frame, bg="#d9c3f7")
    update_frame.pack(pady=20)

    tk.Label(
        update_frame,
        text="Update Student",
        font=("Arial", 18, "bold"),
        bg="#d9c3f7"
    ).grid(row=0, columnspan=2, pady=10)

    tk.Label(
        update_frame,
        text="Enter SR Code:",
        bg="#d9c3f7"
    ).grid(row=1, column=0)

    sr_entry = tk.Entry(update_frame)
    sr_entry.grid(row=1, column=1)

    def find_student():
        sr = sr_entry.get()
        for student in students:
            if student["sr_code"] == sr:
                show_update_fields(student)
                return
        messagebox.showerror("Error", "Student not found")

    tk.Button(
        update_frame,
        text="Find Student",
        command=find_student,
        bg="#6c63ff",
        fg="white"
    ).grid(row=2, columnspan=2, pady=10)

def show_update_fields(student):
    clear_content()
    form = tk.Frame(content_frame, bg="#d9c3f7")
    form.pack(pady=20)
    tk.Label(
        form,
        text="Update Student",
        font=("Arial", 16, "bold"),
        bg="#d9c3f7"
    ).grid(row=0, columnspan=2, pady=10)

    tk.Label(form, text="Name:", bg="#d9c3f7").grid(row=1, column=0)
    name_entry = tk.Entry(form, width=30)
    name_entry.grid(row=1, column=1)
    name_entry.insert(0, student["name"])

    tk.Label(form, text="Program:", bg="#d9c3f7").grid(row=2, column=0)
    program_entry = tk.Entry(form, width=30)
    program_entry.grid(row=2, column=1)
    program_entry.insert(0, student["program"])

    def save_updates():
        student["name"] = name_entry.get()
        student["program"] = program_entry.get()
        save_student_records(students)
        messagebox.showinfo("Success", "Record updated")
        show_view_students()

    tk.Button(
        form,
        text="Save Changes",
        command=save_updates,
        bg="#6c63ff",
        fg="white"
    ).grid(row=3, columnspan=2, pady=10)

# =========================
# DELETE RECORD
# =========================
def show_delete_record():
    clear_content()

    delete_frame = tk.Frame(content_frame, bg="#d9c3f7")
    delete_frame.pack(pady=20)

    tk.Label(
        delete_frame,
        text="Delete Student",
        font=("Arial", 18, "bold"),
        bg="#d9c3f7"
    ).grid(row=0, columnspan=2, pady=10)

    tk.Label(
        delete_frame,
        text="Enter SR Code:",
        bg="#d9c3f7"
    ).grid(row=1, column=0)

    sr_entry = tk.Entry(delete_frame)
    sr_entry.grid(row=1, column=1)

    def delete_student():
        sr = sr_entry.get()
        for i, student in enumerate(students):
            if student["sr_code"] == sr:
                confirm = messagebox.askyesno(
                    "Confirm",
                    f"Delete student {student['name']}?"
                )
                if confirm:
                    students.pop(i)
                    save_student_records(students)
                    messagebox.showinfo("Deleted", "Student deleted successfully")
                    show_view_students()
                return
        messagebox.showerror("Error", "Student not found")

    tk.Button(
        delete_frame,
        text="Delete",
        command=delete_student,
        bg="#6c63ff",
        fg="white"
    ).grid(row=2, columnspan=2, pady=10)

# =========================
# MENU BUTTONS
# =========================
tk.Label(
    menu_frame,
    text="Main Menu",
    font=("Arial", 16, "bold"),
    bg="#b57edc",
    fg="white"
).pack(pady=15)

separator_menu = tk.Frame(menu_frame, height=2, bg="#4B0082")
separator_menu.pack(fill="x", pady=(0, 10))

menu_buttons = [
    ("Add Student", show_add_student),
    ("Add Grade", show_add_grade),
    ("View Student", show_view_students),
    ("Update Record", show_update_record),
    ("Compute Grade", show_compute_grade),
    ("Delete Record", show_delete_record),
    ("Exit", root.destroy)
]

for text, cmd in menu_buttons:
    tk.Button(
        menu_frame,
        text=text,
        width=20,
        height=2,
        bg="#6c63ff",
        fg="white",
        command=cmd
    ).pack(pady=8)

# =========================
# START WITH ADD STUDENT VIEW
# =========================
show_add_student()

root.mainloop()