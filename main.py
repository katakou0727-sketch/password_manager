from repositories.password_repository import PasswordRepository
from services.password_service import PasswordService

def main():
    repo = PasswordRepository()
    service = PasswordService(repo)

    print("起動中")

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

if __name__ == "__main__":
    main()
    
