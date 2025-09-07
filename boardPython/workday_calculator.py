import tkinter as tk
from datetime import datetime, timedelta
from tkinter import messagebox

def calculate_workdays(start_date_str, end_date_str):
    """업무일을 계산하는 함수"""
    try:
        start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
        end_date = datetime.strptime(end_date_str, "%Y-%m-%d")
        
        if start_date > end_date:
            return "시작일이 종료일보다 늦을 수 없습니다."
        
        total_days = (end_date - start_date).days + 1
        workdays = 0
        weekend_days = 0
        
        current_date = start_date
        for i in range(total_days):
            if current_date.weekday() >= 5:  # 주말 (토요일=5, 일요일=6)
                weekend_days += 1
            else:
                workdays += 1
            current_date += timedelta(days=1)
        
        return f"📊 계산 결과\n총 일수: {total_days}일\n업무일: {workdays}일\n주말: {weekend_days}일"
        
    except ValueError:
        return "날짜 형식이 올바르지 않습니다.\n올바른 형식: YYYY-MM-DD"

def on_calculate():
    """계산 버튼 클릭 시 실행"""
    start_date = start_entry.get()
    end_date = end_entry.get()
    
    result = calculate_workdays(start_date, end_date)
    result_label.config(text=result, fg="black")
    
    messagebox.showinfo("완료", "계산이 완료되었습니다!")

# 메인 윈도우
root = tk.Tk()
root.title("업무일 자동계산기 명찬호 버전")
root.geometry("400x350")

# 제목
title_label = tk.Label(root, text="업무일 자동계산기 명찬호 버전", font=("Arial", 16, "bold"))
title_label.pack(pady=20)

# 시작 날짜
start_label = tk.Label(root, text="시작 날짜 (YYYY-MM-DD):")
start_label.pack(pady=5)

start_entry = tk.Entry(root, width=20)
start_entry.pack(pady=5)
start_entry.insert(0, "2025-01-01")

# 종료 날짜
end_label = tk.Label(root, text="종료 날짜 (YYYY-MM-DD):")
end_label.pack(pady=5)

end_entry = tk.Entry(root, width=20)
end_entry.pack(pady=5)
end_entry.insert(0, "2025-12-31")

# 계산 버튼
calculate_button = tk.Button(root, text="계산하기", width=15, height=2, command=on_calculate)
calculate_button.pack(pady=20)

# 결과 표시
result_label = tk.Label(root, text="날짜를 입력하고 계산 버튼을 눌러주세요", 
                       font=("Arial", 15), fg="gray")
result_label.pack(pady=10)

# 프로그램 실행
root.mainloop()