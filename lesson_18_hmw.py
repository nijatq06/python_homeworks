import json
import socket
import urllib.parse
import urllib.request
import urllib.error


class _Response:
    def __init__(self, response):
        self._response = response
        self.status_code = response.status
        self.url = response.url
        self._body = response.read()

    def json(self):
        return json.loads(self._body.decode("utf-8"))

    def raise_for_status(self):
        if not 200 <= self.status_code < 400:
            raise urllib.error.HTTPError(
                self.url,
                self.status_code,
                "HTTP Error",
                self._response.headers,
                None,
            )


class _RequestsCompat:
    class exceptions:
        Timeout = TimeoutError
        HTTPError = urllib.error.HTTPError
        RequestException = urllib.error.URLError

    @staticmethod
    def _request(method, url, params=None, json=None, timeout=10):
        if params:
            separator = "&" if "?" in url else "?"
            url = url + separator + urllib.parse.urlencode(params)

        data = None
        headers = {"Accept": "application/json"}
        if json is not None:
            data = json_module.dumps(json).encode("utf-8")
            headers["Content-Type"] = "application/json"

        request = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return _Response(response)
        except urllib.error.URLError as error:
            if isinstance(error.reason, (socket.timeout, TimeoutError)):
                raise TimeoutError("Server vaxtinda cavab vermedi") from error
            raise

    @staticmethod
    def get(url, params=None, timeout=10, **kwargs):
        return _RequestsCompat._request("GET", url, params=params, timeout=timeout)

    @staticmethod
    def post(url, json=None, timeout=10, **kwargs):
        return _RequestsCompat._request("POST", url, json=json, timeout=timeout)

    @staticmethod
    def patch(url, json=None, timeout=10, **kwargs):
        return _RequestsCompat._request("PATCH", url, json=json, timeout=timeout)

    @staticmethod
    def delete(url, timeout=10, **kwargs):
        return _RequestsCompat._request("DELETE", url, timeout=timeout)


json_module = json
requests = _RequestsCompat()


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
