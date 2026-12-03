import json


def cleandata(data):
    data["users"]=[i for i in data["users"] if i["name"].strip()]
    data["users"]=[i for i in data["users"] if i["friends"] or i["liked_pages"]]
    for i in data["users"]:
        i["friends"]=list(set(i["friends"]))
    # keep the first page for every id, so a repeated id is dropped
    pages={}
    for p in data["pages"]:
        pages.setdefault(p["id"],p)
    data["pages"]=list(pages.values())
    return data


data= json.load(open("data.json"))
print("before:",len(data["users"]),"users,",len(data["pages"]),"pages")
data=cleandata(data)
json.dump(data,open("data1.json","w"))
print("after: ",len(data["users"]),"users,",len(data["pages"]),"pages, saved to data1.json")
