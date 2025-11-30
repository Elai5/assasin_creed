import requests
from bs4 import BeautifulSoup
import time

class BugHunter:
    def __init__(self):
        self.base_url = "https://witcher.gamepedia.com"
        self.session = requests.Session()

    def fetch_page(self, url):
        response = self.session.get(url)
        return BeautifulSoup(response.text, 'html.parser')

    def locate_bugs(self):
        soup = self.fetch_page(f"{self.base_url}/Category:Bug")
        bug_entries = []
        
        for entry in soup.find_all('div', class_='mw-category-group'):
            for link in entry.find_all('a'):
                bug_entries.append(link.get('href'))
                
        return [f"{self.base_url}{entry}" for entry in bug_entries]

    def track_bug(self, bug_page):
        while True:
            soup = self.fetch_page(bug_page)
            print(soup.title.text)  # Display the title of the page
            time.sleep(60)  # Wait before checking again

if __name__ == "__main__":
    hunter = BugHunter()
    bugs = hunter.locate_bugs()
    
    if bugs:
        for bug in bugs:
            print(f"Tracking {bug}")
            hunter.track_bug(bug)
