import requests


#Tapsiriq 1

url = "https://jsonplaceholder.typicode.com/posts"
# cavab = requests.get(url, timeout = 10)
# post = cavab.json()
# print(post["id"])
# print(post["userId"])
# print(post["title"])
# print(post["body"])
# print("Status:",cavab.status_code)
# if cavab.status_code in [200, 204]:
#     print("Ugurlu status!")
# else:
#     print("Xeta bas verdi")
    
#Tapsiriq2

parametrler = {
    "userId": 3
}

cavab = requests.get(
    url,
    params = parametrler,
    timeout = 10
)

postlar = cavab.json()

print("Postlar sayi:", len(postlar))

for post in postlar:
    print(f"ID: {post['id']}, Basliq: {post['title']}")


#Taps3

yeni_post = {
    "userId": 3,
    "title": "Backend Developer",
    "body": "Kursun telebesiyem"
}

sorgu = requests.post(
    url,
    json = yeni_post,
    timeout = 10
)
if sorgu.status_code == 201:
    print("Paylasim ugurla yaradildi")
    print(sorgu.json())
else:
    print("Xeta bas verdi")
    
#Tapsiriq 4

url = "https://jsonplaceholder.typicode.com/posts/7"

deyis = {
    "title": "HTTP dersi tammamlandi"
}

cavab = requests.patch(
    url,
    json = deyis,
    timeout = 10
)

post = cavab.json()
print(post["id"])
print(post["title"])
    #Silme
silme = requests.delete(url, timeout = 10)

print(silme.status_code)
if silme.status_code in [200, 204]:
    print("Silinme sorgusu ugurludur!")
else:
    print("Xeta bas verdi.")
    
#Yekun Tapsiriq


post_id = input("Post ID daxil edin: ")
if not post_id.isdigit() or int(post_id) <= 0:
    print("Duzgun Post ID daxil edin!")

else:
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}" 
    try:
        cavab = requests.get(url, timeout=10)
        cavab.raise_for_status()
        post = cavab.json()
        print("Post tapildi!\n\n")
        print("ID: ",post_id)
        print("Basliq: ", post['title'])
        print("Metn: ", post['body'])

    except requests.exceptions.Timeout:
        print("Server vaxtinda cavab vermedi")
    except requests.exceptions.HTTPError:
        if cavab.status_code == 404:
            print("Bu ID ile post tapilmadi!")
        else:
            print("HTTP xetasi bas verdi")
    except requests.exceptions.RequestException:
        print("Sorgu zamani problem yarandi")
