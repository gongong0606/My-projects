import tkinter as tk
import datetime
def bunken_UI():
    creator = entry_creator.get()
    date01 = entry_date.get()
    title = entry_title.get()
    URL = entry_url.get()
    today01 = datetime.date.today()
    today02 = today01.strftime("%Y年%m月%d日")
    if not date01:
        date02 = ""
    else:
        date01 = f"{date01}/"
        date01 = date01.replace("/", "年", 1)  # 1つ目の "/" だけを "年" に
        date01 = date01.replace("/", "月", 1)  # 残った1つ目の "/" だけを "月" に
        date01 = date01.replace("/", "日", 1)
        date02 = f'({date01}). '
    if not creator:
        creator02 = ""
    else:
        creator02 = f"{creator}. "
    bunken = f"{creator02}{date02}{title}. {URL}. ({today02})."
    result_label.config(text=bunken)
root = tk.Tk()              # 1. ウィンドウの土台を作る
root.title("テスト画面")      # 2. タイトルをつける
root.geometry("400x300")    # 3. 大きさ（横x縦）を決める
             # 4. 画面を表示し続ける（おまじない）
label_creator = tk.Label(root, text="please input creator's name")
label_creator.pack()  # 画面に貼る！
entry_creator = tk.Entry(root)
entry_creator.pack()
label_date = tk.Label(root, text="please input date(YYYY/MM/DD)")
label_date.pack()
entry_date = tk.Entry(root)
entry_date.pack()
label_title = tk.Label(root, text="please input title")
label_title.pack()
entry_title = tk.Entry(root)
entry_title.pack()
label_url = tk.Label(root, text="please input URL")
label_url.pack()
entry_url = tk.Entry(root)
entry_url.pack()
button = tk.Button(root, text="作成", command=bunken_UI)
button.pack()
result_label = tk.Label(root, text="ここに結果が出ます")
result_label.pack()
root.mainloop()
