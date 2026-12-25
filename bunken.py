import datetime
creator=input(' 作成者を入力してください')
date01=input(' 作成日時を入力してください(書式はYYYY/MM/DD)')
title=input(' タイトルを入力してください')
URL=input(' URLを入力してください')
today01=datetime.date.today()
today02=today01.strftime("%Y年%m月%d日")
if not date01:
        date02=""
else:
	date01=f"{date01}/"
	date01 = date01.replace("/", "年", 1)  # 1つ目の "/" だけを "年" に
	date01 = date01.replace("/", "月", 1)  # 残った1つ目の "/" だけを "月" に
	date01 = date01.replace("/","日", 1)
	date02=f'({date01}). '
if not creator:
	creator02=""
else:
	creator02=f"{creator}. "
bunken=f"{creator02}{date02}{title}. {URL}. ({today02})."
print(bunken)
