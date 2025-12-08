import tkinter
import random

# danh sách màu
colours = ['Red','Blue','Green','Pink','Black',
           'Yellow','Orange','White','Purple','Brown']

score = 0
timeleft = 120     # đổi thời gian chơi 30s → 120s


# ==========================
#  HÀM BẮT ĐẦU TRÒ CHƠI
# ==========================
def startGame(event):
    global timeleft
    if timeleft == 120:
        countdown()
        nextColour()


# ==========================
#  HÀM TẠO MÀU TIẾP THEO
# ==========================
def nextColour():
    global score
    global timeleft

    if timeleft > 0:

        # Active ô nhập
        e.focus_set()

        # kiểm tra ĐÚNG
        if e.get().lower() == colours[1].lower():
            score += 2       # đúng → +2 điểm
        elif e.get() != "":
            score -= 1       # sai → -1 điểm

        # xóa ô nhập
        e.delete(0, tkinter.END)

        # xáo trộn màu
        random.shuffle(colours)

        # cập nhật text và màu chữ
        label.config(fg=str(colours[1]), text=str(colours[0]))

        # cập nhật điểm
        scoreLabel.config(text="Score: " + str(score))


# ==========================
#  HÀM ĐẾM NGƯỢC THỜI GIAN
# ==========================
def countdown():
    global timeleft

    if timeleft > 0:
        timeleft -= 1
        timeLabel.config(text="Time left: " + str(timeleft))
        timeLabel.after(1000, countdown)


# ==========================
#  GIAO DIỆN TKINTER
# ==========================
root = tkinter.Tk()
root.title("COLOR GAME")
root.geometry("400x250")

# hướng dẫn
instructions = tkinter.Label(root,
    text="Type the COLOR of the word, not the WORD!",
    font=('Helvetica', 12))
instructions.pack()

# điểm
scoreLabel = tkinter.Label(root, text="Press Enter to Start",
                           font=('Helvetica', 12))
scoreLabel.pack()

# thời gian
timeLabel = tkinter.Label(root, text="Time left: " + str(timeleft),
                          font=('Helvetica', 12))
timeLabel.pack()

# label hiển thị màu
label = tkinter.Label(root, font=('Helvetica', 60))
label.pack()

# ô nhập
e = tkinter.Entry(root)
e.pack()
e.focus_set()

# nhấn Enter để bắt đầu và kiểm tra
root.bind('<Return>', lambda event: [startGame(event), nextColour()])

# chạy giao diện
root.mainloop()
