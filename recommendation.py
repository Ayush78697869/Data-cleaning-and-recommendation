import json

data=json.load(open("data1.json","r"))

def friends1(user_id,data):

    friends={}
    for i in data["users"]:
        friends[i["id"]]=list(set(i["friends"]))
    if user_id not in friends:
        return []
    friends_of_user =friends[user_id]
    # count how many of my friends know each candidate
    mutual={}
    for i in friends_of_user:
        if i not in friends:
             continue
        for j in set(friends[i])-set(friends_of_user)-{user_id}:
            if j in friends:   # skip ids that cleaning removed
                mutual[j]=mutual.get(j,0)+1
    # most mutual friends first, each person listed once
    return sorted(mutual,key=lambda j:(-mutual[j],j))


def show(user_id,data):
    names={i["id"]:i["name"] for i in data["users"]}
    suggestions=friends1(user_id,data)
    print("People",names[user_id],"may know:",suggestions,[names[j] for j in suggestions])


show(1,data)
show(1,json.load(open("data2.json","r")))
