import sqlite3
import tkinter as tk
# import pykakasi 
import sys
import os
import json


# pykakasiを制御しきれず断念。
# いくらspec dataを書き換えてもファイルを指定の位置へ探しに行かず、かつpyinstallerしても中身が更新されない。tempの位置にpykakasiが作られない。pyinstallerをしてもそれらがうまくいかない。2-3週間これに費やして、一度はうまくいっていたと思っていただけに残念。




# リスタート機能を搭載。それを押すと問題が出題されるようにする。画面とか？
# ヒントも含め、答えが分かる人前提に作られている。分からなかった場合の対応も必要


# import glob
# import os

# db_dir = r'C:\Users\19NECK024\AppData\Local\Programs\Python\Python312\Lib\site-packages\pykakasi\data'
# db_files = glob.glob(os.path.join(db_dir, '*.db'))

# datas = [(f, 'pykakasi/data') for f in db_files]
# for entry in datas:
#     print(entry)



def resource_path(relative_path):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

conn = sqlite3.connect(resource_path("japan_quiz/sqlite_zenkoku/zenkoku.sqlite3"))

import shutil

db_src = resource_path("japan_quiz/sqlite_zenkoku/zenkoku.sqlite3")
db_dst = os.path.join(os.getcwd(), "zenkoku_temp.sqlite3")
shutil.copyfile(db_src, db_dst)

conn = sqlite3.connect(db_dst)

# kks = pykakasi.kakasi()
# def to_hiragana(text):
#     result = kks.convert(text)
#     return "".join([r['hira'] for r in result])


v=tk.Tk()
v.title("全国住所あてクイズ（割とハード）")
v.minsize(350,400)

title_label=tk.Label(text="割と難しめ全国住所あてゲーム",font=20)
title_label.pack()

cur=conn.execute("select zip,ken_name,city_name,town_name from ad_address where office_flg=0 AND town_name IS NOT NULL order by random() limit 1")
for i in cur:
    print(i[0],i[1],i[2],i[3],sep=(""))
    zip_code=i[0]
    ken_code=i[1]
    hint1=i[3]
    hint2=i[2]
    qus=tk.Label(text=f"{zip_code}",font=10)
    qus.pack()

where=tk.Label(text="何県でしょうか(漢字+県でお答えください)")
where.pack()

answer_box1=tk.Entry()
answer_box1.pack()

# ヒントを作成。
# ヒントなしなら100点。ヒントは４つ。１つ使うと-10点。
# jsonでヒントを作る。ken_name=key はそのまま使えそう。
# 特産物と著名人だけjson。hint1,2はDBdataから引用する

# 装飾は要思案
# ヒントは４つのボックスを作る。それが押されるとヒントが出てくる。
# ヒントbuttunの設置もする


with open(resource_path("japan_quiz/data/tip.json"), "r", encoding="utf-8") as f:
    tips_data = json.load(f)

# ↓AI使わずに自分の理解で組めた。嬉しさ一入
for i in range(len(tips_data)):
    if tips_data[i]["pref"] == ken_code:
        hint3 = tips_data[i]["product"]
        last_hint = tips_data[i]["famous_person"]
        break

print(hint3,last_hint)



hint_index = 0
score = 100

def show_hint():
    global hint_index, score, a
    if hint_index == 0:
        a=f"町村名は{hint1}"
        hints_label.config(text=a)
        hint_index += 1
        score -= 15
    elif hint_index ==1:
        a+=f"市名は{hint2}"
        hints_label.config(text=a)
        hint_index += 1
        score -= 15
    elif hint_index == 2:
        a+=f"特産物は{hint3}"
        hints_label.config(text=a)
        hint_index += 1
        score -= 15
    elif hint_index == 3:
        a+=f"有名人は{last_hint}"
        hints_label.config(text=a)
        hint_index += 1
        score -= 15
    else:
        hints_label.config(text="これ以上ヒントはありません！")

hint_button = tk.Button(text="ヒントを見る(4回まで)", command=show_hint)
hint_button.pack()

hints_label = tk.Label(text="")
hints_label.pack()



# total_socre=()
# for i in range(len(tip)):
#     if 

# point = f"""
# {
#     {ken_code}:[
#         {tip1:}:{town_code},
#         {tip2}:{city_code},
#         {tip3}:{(jsonの特産品)},
#         {tip4}:{(jsonの有名人))}
#         ]
# }


# """




def really():
    # get1 = to_hiragana(answer_box1.get().strip().replace("都", "").replace("府", "").replace("県", ""))
    # correct = to_hiragana(ken_code.replace("都", "").replace("府", "").replace("県", ""))
    get1 = answer_box1.get().strip().replace("都", "").replace("府", "").replace("県", "")
    correct = ken_code.replace("都", "").replace("府", "").replace("県", "")
    answer_box1.delete(0, tk.END)

    if get1 == correct:
        answer_box2.config(text=f"正解! {ken_code}! スコア: {score}点")
    else:
        answer_box2.config(text=f"不正解。正解は{ken_code}でした。")


btn=tk.Button(v,text="final answer?",command=really)
btn.bind("<Return>", lambda event: really())
btn.pack()
btn.focus_set()

answer_box2=tk.Label(text="",fg="red")
answer_box2.pack()





v.mainloop()

conn.close()
