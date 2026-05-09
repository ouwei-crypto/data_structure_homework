class StudentManager:
    def __init__(self):
        self.students = []

    def insert_student(self, student_id, name, age):
        new_student = {"id": student_id, "name": name, "age": age}

        if not self.students:
            self.students.append(new_student)
            print(f"✅ 成功插入首位学生：{name} (学号: {student_id})")
            return

        inserted = False
        for i in range(len(self.students)):
            if int(self.students[i]["id"]) > int(student_id):
                self.students.insert(i, new_student)
                inserted = True
                break

        if not inserted:
            self.students.append(new_student)

        print(f"✅ 成功插入学生：{name} (学号: {student_id})")

    def delete_student(self, student_id):
        for i in range(len(self.students)):
            if self.students[i]["id"] == student_id:
                deleted_name = self.students[i]["name"]
                del self.students[i]
                print(f"🗑️ 成功删除学生：{deleted_name} (学号: {student_id})")
                return
        print(f"❌ 删除失败：找不到学号为 {student_id} 的学生。")

    def display_all(self):
        if not self.students:
            print("⚠️ 系统中暂无任何学生信息。")
            return

        print("\n" + "=" * 35)
        print(f"{'学号':<10} | {'姓名':<10} | {'年龄':<5}")
        print("-" * 35)
        for s in self.students:
            print(f"{s['id']:<10} | {s['name']:<10} | {s['age']:<5}")
        print("=" * 35 + "\n")

    def find_student(self, student_id):
        for s in self.students:
            if s["id"] == student_id:
                print(f"🔍 查找到学生信息 -> 学号: {s['id']}, 姓名: {s['name']}, 年龄: {s['age']}")
                return s
        print(f"❌ 查找失败：找不到学号为 {student_id} 的学生。")
        return None

    def update_student(self, student_id, new_name=None, new_age=None):
        student = self.find_student(student_id)
        if student:
            if new_name:
                student["name"] = new_name
            if new_age:
                student["age"] = new_age
            print(f"✏️ 学号 {student_id} 的信息更新成功！")
        else:
            pass


def main():
    manager = StudentManager()

    while True:
        print("\n=== 学生信息管理系统 ===")
        print("1. 插入学生信息")
        print("2. 删除学生信息")
        print("3. 显示所有学生")
        print("4. 查找学生信息")
        print("5. 更新学生信息")
        print("0. 退出系统")

        choice = input("请输入操作编号 (0-5): ")

        if choice == '1':
            sid = input("请输入学号 (仅限数字): ")
            name = input("请输入姓名: ")
            age = input("请输入年龄: ")
            manager.insert_student(sid, name, age)

        elif choice == '2':
            sid = input("请输入要删除的学号: ")
            manager.delete_student(sid)

        elif choice == '3':
            manager.display_all()

        elif choice == '4':
            sid = input("请输入要查找的学号: ")
            manager.find_student(sid)

        elif choice == '5':
            sid = input("请输入要更新的学号: ")
            name = input("请输入新姓名 (直接回车表示不修改): ")
            age = input("请输入新年龄 (直接回车表示不修改): ")
            manager.update_student(sid, name if name else None, age if age else None)

        elif choice == '0':
            print("👋 感谢使用，再见！")
            break
        else:
            print("⚠️ 输入无效，请重新输入。")
if __name__ == "__main__":
    main()