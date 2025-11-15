import pyautogui
import webbrowser
import os
import subprocess
import time

class AutomationManager:
    def __init__(self):
        pyautogui.FAILSAFE = True
        self.app_paths = self._setup_application_paths()
    
    def _setup_application_paths(self):
        paths = {
            'notepad': 'notepad.exe',
            'calculator': 'calc.exe',
            'paint': 'mspaint.exe',
            'chrome': 'chrome.exe',
            'firefox': 'firefox.exe',
            'word': 'winword.exe',
            'excel': 'excel.exe',
            'powerpoint': 'powerpnt.exe',
            'browser': 'chrome.exe',
            'code': 'code.exe'
        }
        return paths
    
    def open_application(self, app_name):
        app_name_lower = app_name.lower()
        
        for known_app, path in self.app_paths.items():
            if known_app in app_name_lower:
                try:
                    os.startfile(path)
                    time.sleep(1)
                    return True
                except:
                    try:
                        subprocess.Popen(path)
                        time.sleep(1)
                        return True
                    except:
                        pass
        
        try:
            os.startfile(app_name)
            time.sleep(1)
            return True
        except:
            pass
        
        return False
    
    def web_search(self, query):
        search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
        webbrowser.open(search_url)
        time.sleep(1)
    
    def type_text(self, text):
        time.sleep(1)
        pyautogui.write(text, interval=0.05)
    
    def take_screenshot_region(self, region=None):
        if region:
            screenshot = pyautogui.screenshot(region=region)
        else:
            screenshot = pyautogui.screenshot()
        return screenshot
    
    def click_position(self, x, y):
        pyautogui.click(x, y)
    
    def hotkey(self, *keys):
        pyautogui.hotkey(*keys)
    
    def scroll(self, clicks):
        pyautogui.scroll(clicks)