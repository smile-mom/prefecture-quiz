import random
import os
import tkinter as tk
from PIL import Image, ImageTk

#メインウィンドウ
root = tk.Tk()
root.title("都道府県アプリ")

#メインウィンドウの画像
bg_img = Image.open("map.png").resize((1000, 800))
bg_photo = ImageTk.PhotoImage(bg_img)

#キャンバス
canvas = tk.Canvas(root, width=1000, height=800)
canvas.pack()
canvas.create_image(0, 0, anchor=tk.NW, image=bg_photo)

#辞書型都道府県データ
pref_number_map = {
    1: "北海道",
    2: "青森県",
    3: "岩手県",
    4: "宮城県",
    5: "秋田県",
    6: "山形県",
    7: "福島県",
    8: "茨城県",
    9: "栃木県",
    10: "群馬県",
    11: "埼玉県",
    12: "千葉県",
    13: "東京都",
    14: "神奈川県",
    15: "新潟県",
    16: "富山県",
    17: "石川県",
    18: "福井県",
    19: "山梨県",
    20: "長野県",
    21: "岐阜県",
    22: "静岡県",
    23: "愛知県",
    24: "三重県",
    25: "滋賀県",
    26: "京都府",
    27: "大阪府",
    28: "兵庫県",
    29: "奈良県",
    30: "和歌山県",
    31: "鳥取県",
    32: "島根県",
    33: "岡山県",
    34: "広島県",
    35: "山口県",
    36: "徳島県",
    37: "香川県",
    38: "愛媛県",
    39: "高知県",
    40: "福岡県",
    41: "佐賀県",
    42: "長崎県",
    43: "熊本県",
    44: "大分県",
    45: "宮崎県",
    46: "鹿児島県",
    47: "沖縄県"
}

#初期設定
prefecture_list = []#都道府県名のリスト
prefecture_image_dictionary = {}#都道府県名:画像の辞書
pref_files = "pref_images_fixed"

#prefecture_image_dictionaryの作成
for filename in sorted(os.listdir(pref_files)):
    if filename.endswith(".png"):
        name = os.path.splitext(filename)[0]
        pref_image = Image.open(os.path.join(pref_files, filename)).resize((1000, 800))
        prefecture_image_dictionary[name] = ImageTk.PhotoImage(pref_image)##要チェック##


#出題管理
prefecture_list = list(prefecture_image_dictionary.keys())#list()とする
remaining_questions = prefecture_list.copy()
question = random.choice(remaining_questions)
answered = False#回答済みor未回答の状態を示す変数
correct_question = 0#正解した問題数を示す変数
solved_question = 0#回答した問題数を示す変数





def next_question():
    global remaining_questions, solved_question, question, answered

    if not remaining_questions or solved_question >= 20:
        show_result_window()
        return

    question = random.choice(remaining_questions)
    remaining_questions.remove(question)#最終行にしても動作はするが、処理の意味を考えると「選んだ直後に削除」しておく今の位置の方が自然でバグを避けられる

    label.config(text=f"{question}を番号で選んでね", bg="white", font=("Helvetica", 18, "bold"))#config() を使うときに pack() を書き直す必要はなし

    entry.delete(0, tk.END)
    answered = False


def check_answer():
    global answered, question, correct_question, solved_question

    try:
        user_choice = int(entry.get())

        for k, v in pref_number_map.items():
            if v == question:
                correct_answer = k
                break
        is_correct = (user_choice == correct_answer)

        if 1 <= user_choice <= 47:
            if is_correct:
                correct_question += 1
            solved_question += 1
            answered = True
            show_answer_window(is_correct, correct_answer)
            if solved_question >=20:
                root.after(1000, show_result_window)
        else:
            label.config(text= "１から４７の中から数字を選んでね！")
    except ValueError:
        label.config(text= "数値以外が入力されています！１から４７の中から数字を選んでね！")




def show_answer_window(is_correct, correct_answer):
    global question
    answer_win = tk.Toplevel(root)
    answer_win.title("答え")
    answer_win.geometry("1000x900")

    msg= f"大正解！"if is_correct else f"残念！正解は{correct_answer}番:{question}だよ！"
    answer_label = tk.Label(answer_win, text=msg, bg="white")
    answer_label.pack()
    img_label = tk.Label(answer_win, image=prefecture_image_dictionary[question])
    img_label.pack()

    def go_next(event=None):
        global answered
        answered = False
        answer_win.destroy()
        next_question()

    the_next_button = tk.Button(answer_win, text="次の問題へ進む", command=go_next)
    the_next_button.pack()
    answer_win.bind("<Return>", go_next)



def show_result_window():
    global correct_question
    result_win = tk.Toplevel(root)
    result_win.title("結果発表〜！")

    score_label = tk.Label(result_win, text=f"あなたのスコアは{correct_question}/20でした！")
    score_label.pack()

    if 0 <= correct_question <= 5:
        user_level = "たまごレベル"
    elif 6 <= correct_question <= 15:
        user_level = "ひよこレベル"
    else:
        user_level = "ちょうちょレベル"

    level_label = tk.Label(result_win, text=f"あなたのレベルは{user_level}です")
    level_label.pack()


def handle_enter(event):
    global answered
    if not answered:
        check_answer()

#コントロールパネル
control_flame = tk.Frame(root, bg="white")
control_flame.pack()
#ラベル
label = tk.Label(control_flame, text=f"{question}を番号で選んでね")
label.pack()
#入力欄
entry = tk.Entry(control_flame)
entry.pack()
#「答える」ボタン
answer_botton = tk.Button(control_flame, text="答える", command=check_answer)
#「次の問題」ボタン
next_botton = tk.Button(control_flame, text="次の問題", command=next_question)
answer_botton.pack()
next_botton.pack()

next_question()

root.bind("<Return>", handle_enter)
root.mainloop()



