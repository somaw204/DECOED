import time
import random
import requests
from bs4 import BeautifulSoup
from faker import Faker

PROXY_SOURCES = [
    "https://raw.githubusercontent.com/ERRORDEATH-403/PROXY/main/http.txt",
    "https://raw.githubusercontent.com/ERRORDEATH-403/PROXY/main/http_proxies.txt",
]

def load_proxies():
    proxies = []
    for url in PROXY_SOURCES:
        try:
            resp = requests.get(url, timeout=1)
            if resp.status_code == 200:
                proxies.extend(line.strip() for line in resp.text.splitlines() if line.strip())
        except requests.RequestException:
            continue
    return proxies

def get_random_proxy(proxies_list):
    return {"http": random.choice(proxies_list)} if proxies_list else None

def generate_user_agent():
    android_versions = ['9', '10', '11', '12', '13']
    devices = [
        'Infinix X682C',
        'Redmi Note 9 Pro',
        'V2111 Build/SP1A.210812.003',
        'HLK-AL00 Build/HONORHLK-AL00',
        'ASUS_Z01QD',
        'Redmi 4A Build/MMB29M',
    ]
    browser_engines = [
        'AppleWebKit/537.36 (KHTML, like Gecko) Chrome/',
        'AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/9.2 Chrome/'
    ]
    browsers = [
        'Mobile Safari/537.36',
        'UCBrowser/11.4.8.1012 Mobile Safari/537.36'
    ]

    version = random.choice(android_versions)
    device = random.choice(devices)
    engine = random.choice(browser_engines)
    browser = random.choice(browsers)
    chrome_version = random.randint(80, 114)
    build = random.randint(4200, 5900)
    return f"Mozilla/5.0 (Linux; Android {version}; {device}) {engine}{chrome_version}.0.0.{build} {browser}"

def fake_philippines():
    faker = Faker('en_PH')
    return faker.first_name(), faker.last_name()

def fake_indonesia():
    faker = Faker('id_ID')
    return faker.first_name(), faker.last_name()

def fake_vietnamese():
    faker = Faker('vi_VN')
    return faker.first_name(), faker.last_name()

def extractor(html):
    soup = BeautifulSoup(html, 'html.parser')
    return [a.get('href') for a in soup.find_all('a')]

def main():
    print("INSTALL MODULES...\nIT WILL TAKE SOME SECONDS...")
    time.sleep(1)
    proxies_list = load_proxies()
    proxy = get_random_proxy(proxies_list)
    print(f"Loaded {len(proxies_list)} proxies; sample: {proxy}")
    print(f"Example user agent: {generate_user_agent()}")
    print(f"Fake names: {fake_philippines()}, {fake_indonesia()}, {fake_vietnamese()}")

if __name__ == '__main__':
    main()
