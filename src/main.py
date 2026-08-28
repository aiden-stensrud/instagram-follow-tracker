from bs4 import BeautifulSoup

'''
Initialize list of users you follow
'''
def init_following(path: str) -> list:
    with open(f"{path}/connections/followers_and_following/following.html", 'r') as f:
        soup = BeautifulSoup(f.read(), "html.parser")
        strs = [text for text in soup.stripped_strings]
        i = 5
        following = []
        while i < len(strs):
            if not strs[i].startswith("__deleted__"):
                following.append(strs[i])
            i += 3
        return following

'''
Initialize list of users that follow you
'''
def init_followers(path) -> list:
    with open(f"{path}/connections/followers_and_following/followers_1.html", 'r') as f:
        soup = BeautifulSoup(f.read(), "html.parser")
        strs = [text for text in soup.stripped_strings]
        i = 4
        followers = []
        while i < len(strs):
            if not strs[i].startswith("__deleted__"):
                followers.append(strs[i])
            i += 2
    return followers

def main(folder_path: str) -> list:
    following = init_following(folder_path)
    followers = init_followers(folder_path)
    nfb = []
    for user in following:
        if user not in followers:
            nfb.append(user)
    return nfb