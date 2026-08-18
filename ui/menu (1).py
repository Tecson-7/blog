class menu:
    @staticmethod
    def welcome():
        print("\n---------------BLOG APP---------------")
        print("1. login")
        print("2. Register")
        print("3. EXIT")

    @staticmethod
    def logged_in_menu(user):
        print(f"\n ----------Welcome,{user.full_name}-----------")
        print("1. Create post")
        print("2. List Posts")
        print("3. Update posts")
        print("4. Delete Post")
        print("5. Logout")

    