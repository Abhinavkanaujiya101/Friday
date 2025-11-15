import requests
from bs4 import BeautifulSoup

class WebIntegration:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def fetch_webpage_content(self, url):
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')
            
            title = soup.title.string if soup.title else "No title"
            paragraphs = soup.find_all('p')
            text_content = ' '.join([p.get_text() for p in paragraphs[:5]])
            
            return {
                'title': title,
                'content': text_content[:500] + '...' if len(text_content) > 500 else text_content
            }
        except Exception as e:
            return {'title': 'Error', 'content': str(e)}
    
    def get_weather(self, city):
        try:
            url = f"http://wttr.in/{city}?format=%C+%t+%w+%h"
            response = requests.get(url)
            return f"Weather in {city}: {response.text}"
        except:
            return "Could not fetch weather data"