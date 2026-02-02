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
                            passwords = service.list_passwords()
                            for i, item in enumerate(passwords):
                                print(f"{i+1}. {item['service']} | {item['user_id']} | {item['password']}")
                                    
                            #コピーの選択
                            while True:
                                copy_choice = input("コピーしたい番号を入力（qで終了）: ")

                                if copy_choice.isdigit():
                                    idx = int(copy_choice) - 1
                                    if 0 <= idx < len(passwords):
                                        service.copy_to_clipboard(passwords[idx]['password'])
                                elif copy_choice == "q":
                                    break


                        elif choice == "3":
                            keyword = input("検索キーワード: ")
                            results = service.search_passwords(keyword)
                            for i, item in enumerate(results):
                                print(f"{i+1}. {item['service']} | {item['user_id']} | {item['password']}")
                            if not results:
                                print("見つかりませんでした。")
                             #コピーの選択
                            while True:
                                    copy_choice = input("コピーしたい番号を入力（qで終了）: ")

                                    if copy_choice.isdigit():
                                        idx = int(copy_choice) - 1
                                        if 0 <= idx < len(results):
                                            service.copy_to_clipboard(results[idx]['password'])
                                    elif copy_choice == "q":
                                        break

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
    
