import sqlite3

# 1. データベースの準備
def init_db():
    conn = sqlite3.connect('my_data.db')
    cursor = conn.cursor()
    # テーブル作成（名前と感想を保存）
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS collections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            memo TEXT
        )
    ''')
    conn.commit()
    conn.close()

# 2. データを登録する機能
def add_item(name, memo):
    conn = sqlite3.connect('my_data.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO collections (name, memo) VALUES (?, ?)', (name, memo))
    conn.commit()
    conn.close()
    print(f"「{name}」を登録しました！")

# 3. データを表示する機能
def show_items():
    conn = sqlite3.connect('my_data.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM collections')
    rows = cursor.fetchall()
    print("\n--- 現在の登録リスト ---")
    for row in rows:
        print(f"ID:{row[0]} | 名前:{row[1]} | 感想:{row[2]}")
    print("------------------------\n")
    conn.close()

# メイン処理
if __name__ == "__main__":
    init_db()
    while True:
        print("1: 登録 / 2: 表示 / 3: 終了")
        choice = input("番号を選んでください: ")
        
        if choice == '1':
            name = input("名前を入力: ")
            memo = input("メモ・感想を入力: ")
            add_item(name, memo)
        elif choice == '2':
            show_items()
        elif choice == '3':
            break