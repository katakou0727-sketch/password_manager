from repositories.password_repository import PasswordRepository
from services.password_service import PasswordService
import getpass

def main():
    repo = PasswordRepository()
    service = PasswordService(repo)

    while True:
        auth_data = repo.get_auth()
        print("起動中")
        #パスワードの入力

        if auth_data is None:
            print("--- 初期設定 ---")
            mp = getpass.getpass("新しくマスターパスワードを設定してください: ")
            service.register(mp)
            continue
        else:
            attempts = 0
            max_attempts = 3

            while attempts < max_attempts:
                mp = getpass.getpass("マスターパスワードを入力してください (qで終了): ")
                if mp.lower() == 'q':
                    print("プログラムを終了します。")
                    return

                if service.authenticate(mp):
                    print("ログイン成功！")
                    while True:
                        print("\n=== Password Manager (MVP) ===")
                        print("1. 登録")
                        print("2. 一覧表示")
                        print("3. 検索")
                        print("4. 終了")
                            
                        choice = input("選択: ")

                        if choice == "1":
                            service_name = input("サービス名: ")
                            user_id = input("ユーザーID: ")
                            password = input("パスワード: ")
                            service.add_password(service_name, user_id, password)
                            print("登録しました。")

                        elif choice == "2":
                            for item in service.list_passwords():
                                print(f"{item['service']} | {item['user_id']} | {item['password']}")

                        elif choice == "3":
                            keyword = input("検索キーワード: ")
                            results = service.search_passwords(keyword)
                            for item in results:
                                print(f"{item['service']} | {item['user_id']} | {item['password']}")
                            if not results:
                                print("見つかりませんでした。")

                        elif choice == "4":
                                service.logout() 
                                print("プログラムを終了します。")
                                return
                else:
                    attempts += 1
                    print(f"パスワードが正しくありません。")
            
            if attempts >= max_attempts:
                print("試行回数の上限を超えました。プログラムを終了します。")
                return

    

if __name__ == "__main__":
    main()
    
