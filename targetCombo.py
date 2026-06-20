# Norifumi Konndo
# targetCombo.py
# READMEを参照
import os
import glob
import csv

history = []
_root = ["チョキ", "パー", "グー",""]

#csvファイルの読み込み
_csvPath = glob.glob("homeAppliances/*.csv")
_appliancesFiles = [os.path.splitext(os.path.basename(f))[0] for f in _csvPath]

print("家電一覧：", _appliancesFiles)
select = input("家電を選択してください：")

if select not in _appliancesFiles:
    print("存在しない家電です。")
    exit()

with open(f"homeAppliances/{select}.csv", encoding="utf-8") as f:
    combos = {
        tuple(row["combo"].split("-")): row["action"]
        for row in csv.DictReader(f)
    }


while True:
    _move = input("動きを入力：")
    
    if _move == "":
        combo = tuple(history)
        print(combos.get(combo, "そのコンボは存在しません。"))
        history.clear()
        continue

    if _move not in _root:
        print("入力が不正です。")
        history.clear()
        continue

    history.append(_move)

    if not any(c[:len(history)] == tuple(history) for c in combos):
        print("ないです。")
        history.clear()
    else:
        print("現在の履歴：", history)



