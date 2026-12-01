# git
git pull origin no-pygame

git add .
git commit -m "update"
git push origin no-pygame

# rpi terminal
sudo shutdown -h now

source ~/pi-game/env/bin/activate
python ~/pi-game/2026-ESW-project/main_pil.py

# 화면 출력 공간
frame = tk.Label(root)
frame.pack()

# 배경 복사
copy = background.copy()

# 그림 그리기 도구
on_copy = ImageDraw.Draw(copy)

# 오브젝트 그리기
on_copy.ellipse(...)

# 이미지 확대
big_copy = copy.resize(...)

# Tkinter 이미지로 변환
tk_copy = ImageTk.PhotoImage(big_copy)

# 화면 출력
frame.configure(image=tk_copy)

# 이미지 참조 유지
frame.image = tk_copy