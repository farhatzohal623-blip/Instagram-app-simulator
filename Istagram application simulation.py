

class User:
    def __init__(self, username):
        self.username = username
        self.followers = []
        self.following = []
        self.friends = []
        self.posts = []
        self.saved = []

    def follow(self, user):
        self.following.append(user)
        user.followers.append(self)
        if user in self.followers:
            self.friends.append(user)
            user.friends.append(self)

    def unfollow(self, user):
        if user in self.following:
            self.following.remove(user)
            user.followers.remove(self)
            print("User unfollowed")
        else:
            print("User not found")

    def add_post(self, title, content):
        post = {
            "id": len(self.posts) + 1,
            'title': title,
            "content": content
        }
        self.posts.append(post)
        return post

    def show_posts(self, id_):
        for p in self.posts:
            if p["id"] == id_:
                return p
        else:
            return False

    def save_post(self, post):
        for save in self.saved:
            if save == post:
                print(f"Post already exist")
                return False
        else:
            if post:
                self.saved.append(post)
            else:
                print("post not saved")
                return False

    def show_followers(self):
        if self.followers:
            print(f"followers of {self.username}")
            for f in self.followers:
                print(f.username)
        else:
            print("No followers")

    def change_username(self, new_username):
        self.username = new_username


ali = User("ali001")
ali.add_post("Iran peace", "usa tried to make peace with iran")
ali.add_post("Barcolona lost to atlentic", "they lost the match by 2 goals")

x = ali.show_posts(1)

ahmad = User("ahmad jan")
ahmad.add_post("picnic", "we went to the greatest countries")
ahmad.save_post(x)
print(ahmad.saved)
maryam = User("maryam")

ali.follow(ahmad)
ali.follow(maryam)
maryam.follow(ali)
ahmad.follow(ali)

jawid = User("jawid")
jawid.username = "jawid1111"
jawid.change_username("jawid 001")
print(jawid.username)


jawid.show_followers()
ali.show_followers()
ahmad.show_followers()
maryam.show_followers()


ali.unfollow(maryam)


print("ali friends")
for i in ali.friends:
    print(i.username)
print("\nahmad friends")
for i in ahmad.friends:
    print(i.username)



for i in ali.following:
    print(i.username)

print(maryam.followers)
ali.unfollow(maryam) 





