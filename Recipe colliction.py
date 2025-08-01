
import customtkinter as ctk
import json
from tkinter import messagebox

# إعدادات الواجهة
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")
app = ctk.CTk()
app.geometry("1000x700")
app.title("📖 Recipe Book")
MainFile = "recipes.json"
# تحميل الوصفات
def load_recipes():
    try:
        with open("recipes.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

recipes_data = load_recipes()

# ====== Sidebar لعرض الوصفات ======
sidebar = ctk.CTkFrame(app, width=200)
sidebar.pack(side="left", fill="y", padx=10, pady=10)

label = ctk.CTkLabel(sidebar, text="الوصفات", font=("Changa", 20, "bold"))
label.pack(pady=10)

def load_recipe_into_boxes(name):
    recipe = recipes_data.get(name, {})
    if recipe:
        recipename.delete("1.0", "end")
        recipename.insert("1.0", name)
        ingredbox.delete("1.0", "end")
        ingredbox.insert("1.0", recipe.get("ingredients", ""))
        instbox.delete("1.0", "end")
        instbox.insert("1.0", recipe.get("instructions", ""))

for r_name in recipes_data:
    btn = ctk.CTkButton(sidebar, text=r_name, font=("Changa", 18),
                        command=lambda n=r_name: load_recipe_into_boxes(n))
    btn.pack(pady=5, fill="x")

# ====== عناصر الإدخال ======
main_frame = ctk.CTkFrame(app)
main_frame.pack(padx=10, pady=10, fill="both", expand=True)

# اسم الوصفة
name_label = ctk.CTkLabel(main_frame, text="الاسم:", text_color="gray", font=("Changa", 30, "bold"))
name_label.pack(pady=5)

recipename = ctk.CTkTextbox(main_frame, width=600, height=50, font=("Changa", 30, "bold"), corner_radius=16)
recipename.pack()

# مكونات الوصفة
ingred_label = ctk.CTkLabel(main_frame, text="المكونات:", text_color="gray", font=("Changa", 30, "bold"))
ingred_label.pack(pady=15)

ingredbox = ctk.CTkTextbox(main_frame, width=600, height=100, font=("Changa", 20, "bold"), corner_radius=16)
ingredbox.pack()

# تعليمات التحضير
inst_label = ctk.CTkLabel(main_frame, text="الطريقة:", text_color="gray", font=("Changa", 30, "bold"))
inst_label.pack(pady=15)

instbox = ctk.CTkTextbox(main_frame, width=600, height=100, font=("Changa", 20, "bold"), corner_radius=16)
instbox.pack()
def save_buttton():
    name = recipename.get("1.0", "end").strip()
    ingredients = ingredbox.get("1.0", "end").strip()
    instrutions = instbox.get("1.0", "end").strip()  # خدت بالك؟ كنت نسيت .strip()

    if not name:
        messagebox.showerror("خطأ", "دخل الاسم يا نجم")
        return

    recipes_data[name] = {
        "ingredients": ingredients,
        "instructions": instrutions  # كنت كاتبها غلط: instr**u**tions مش instr**u**tions
    }

    with open(MainFile, "w", encoding="utf-8") as f:
        json.dump(recipes_data, f, ensure_ascii=False, indent=4)

    messagebox.showinfo("تم", "تم حفظ الوصفة بنجاح ✅")

    # 🔥 هنا السطر الجديد عشان الزرار يظهر في الـ sidebar
    btn = ctk.CTkButton(sidebar, text=name, font=("Changa", 18),
                        command=lambda n=name: load_recipe_into_boxes(n))
    btn.pack(pady=5, fill="x")

save_btn = ctk.CTkButton(app,text="💾حفظ الوصفة",fg_color="green",corner_radius=16,command=save_buttton,width=50,font=("Changa",24,"bold"))
save_btn.pack(pady = 20)
def reload_sidebar():
    for widget in sidebar.winfo_children():
        if isinstance(widget, ctk.CTkButton) and widget.cget("text") != "الوصفات":
            widget.destroy()

    for r_name in recipes_data:
        btn = ctk.CTkButton(sidebar, text=r_name, font=("Changa", 18),
                            command=lambda n=r_name: load_recipe_into_boxes(n))
        btn.pack(pady=5, fill="x")

def delete_button():
    
    name = recipename.get("1.0", "end").strip()
    if not name:
        messagebox.showerror("خطأ", "مفيش اسم عشان نحذفه!")
        return

    if name not in recipes_data:
        messagebox.showwarning("⚠️", "الوصفة دي مش موجودة أصلاً.")
        return

    confirm = messagebox.askyesno("تأكيد", f"هل أنت متأكد إنك عاوز تحذف الوصفة: {name}؟")
    if confirm:
        # حذف من البيانات
        del recipes_data[name]

        # حفظ الملف من جديد
        with open(MainFile, "w", encoding="utf-8") as f:
            json.dump(recipes_data, f, ensure_ascii=False, indent=4)

        # إعادة تحميل الواجهة
        reload_sidebar()

        # تفريغ الصناديق
        recipename.delete("1.0", "end")
        ingredbox.delete("1.0", "end")
        instbox.delete("1.0", "end")

        messagebox.showinfo("تم", "تم حذف الوصفة بنجاح ✅")
delete_btn = ctk.CTkButton(app, text="🗑 حذف الوصفة", 
                           fg_color="#b00020",  # أحمر غامق مريح
                           hover_color="#8b001a",  # لون عند التمرير بالماوس
                           corner_radius=16, 
                           font=("Changa", 24, "bold"),
                           command=delete_button, 
                           width=300,  # نفس عرض زر الحفظ
                           height=50)  # ارتفاع مظبوط
delete_btn.pack(pady=10)

app.mainloop()