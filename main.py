import mysql.connector
from repositories.user_repository import userrepository
from repositories.blog_repository import blogrepository
from services.auth_service import authservice
from services.blog_service import blogservice
from ui.menu import menu
from utils.validations import validate_required,validate_user_id

class blogapp:
    def _init_(self):
        self.auth_service=authservice(userrepository())
        self.blog_service=blogservice(blogrepository())
        self.current_user=None

    def run(self):
        while True:
            if self.current_user is None:
                menu.welcome()
                choice=input("enter ur choice")

                if choice=="1":
                    self.login()
                elif choice=="2":
                    self.register()
                elif choice=="3":
                    print("GOod bye")
                break
            else:
                print("Invalid choice")
        else:
            self.logged_in_menu()
    def register(self):
        print("\n -----REgister----")
        user_id=input("Enter user id:")
        Valid,message=validate_user_id(user_id)
        if not valid:
            print(message)
            return
        password=input("Enter password: ")
        Valid,message=validate_required(password,"password")
        if not valid:
            print(message)
            return
        first_name=input("Enter first name: ")
        valid,message=validate_required(first_name,"first name")
        if not valid:
            print(message)
            return

        last_name=input("Enter last name :")
        valid,message=validate_required(last_name,"last name")
        if not valid:
            print(message)
            return


        try:
            success,message=self.auth_service.register(
                user_id.strip(),
                password,
                first_name.strip(),
                last_name.strip()
            )
            print(message)
        except mysql.connector.Error as e:
            print("Database operation failed:",e)

    def login(self):
        print("\n ======lOgin======")
        user_id=input("enter user id: ")
        password=input("Enter password: ")
        if not user_id or not password:
            print("User id and password cannot match")
            return
        try:
            user=self.auth_service.login(user_id,password)
            if user:
                self.current_user=userrepository(f"login success .welccome,{user.full_name}")
            else:
                print("Invalid user Id or password")
        except mysql.connector.Error as e:
            print("Database operation failed",e)

    def logged_in_menu(self):
        menu.logged_in_menu(self.current_user)
        choice=input("enter ur choice : ")
        if choice=="1":
            self.create_post()
        elif choice=="2":
            self.list_posts()
        elif choice=="3":
            self.update_post()
        elif choice=="4":
            self.delete_post()
        elif choice=="5":
            self.logout()
        else:
            print("Invalid choice")


    def create_post(self):
        print("\n -----------CREATE POST------------")
        title=input("Enter title: ")
        valid,message=validate_required(title,"Title")
        if not valid:
            print(message)
            return
        description=input("enter description: ")
        valid,message=validate_required(description,"Description")
        if not valid:
            print(message)
            return

        try:
            self.blog_service.create_post(
                self.current_user,
                title.strip(),
                description.strip()
            )
            print("Post created successfully")
        except mysql.connector.Error as e:
            print("Database operation failed:",e)

    def list_posts(self):
        print("\n ------------Recent posts")
        try:
            posts=self.blog_service.list_posts()
            if not posts:
                print(" No posts available")
                return
            for post in posts:
                print("\n ----------------")
                print("Blog ID: ",post["blog_id"])
                print("Author:",post["author_name"])
                print("Title:",post["title"])
                print("Description:",post["description"])
                print("posted:",post["created_at"])
        except mysql.connector.Error as e:
            print("Database OPeration failed:",e)

    def update_post(self):
        print("\n --------update post---------")
        try:
            blog_id=int(input("Enter blog Id:"))
        except ValueError:
            print("Blog Id must be a number")
            return
        title=input("Enter new title: ")
        valid,message=validate_required(title,"title")
        if not valid:
            print(message)
            return
        description=input("Enter new description:")
        valid,message=validate_required(description,"description")
        if not valid:
            print(message)
            return
        try:
            updated=self.blog_service.update_post(
                self.current_user,
                blog_id,
                title.strip(),
                description.strip()
            )

            if updated:
                print("Post update successfully")
            else:
                print("Post not found or you are not the owner of this post")
        except  mysql.connector.Error as e:
            print("Database operation failed:",e)

            


    def delete_post(self):
        print("\n -----------Delete post---------")
        try:
            blog_id=int(input("Enter blog id:"))
        except ValueError:
            print("Blog id must be a number")
            return
        try:
            deleted=self.blog_service.delete_post(
                self.current_user,
                blog_id
            )
            if deleted:
                print("Post deleted successfully")
            else:
                print("Post not found")
        except mysql.connector.Error as e:
            print("Database operation failed:",e)

    def logout(self):
        self.current_user=None
        print("Logged out successfully")
if _name=="main_":
    app=blogapp()
    app.run()