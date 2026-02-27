import requests

if __name__ == '__main__':
    url = 'http://127.0.0.1:8000/verify'
    data = {'title': 'My Test Title'}
    r = requests.post(url, json=data)
    print(r.status_code, r.json())
