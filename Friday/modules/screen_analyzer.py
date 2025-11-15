import pyautogui
import cv2
import pytesseract
from PIL import Image, ImageGrab
import numpy as np
import time
import os

class ScreenAnalyzer:
    def __init__(self):
        self.setup_tesseract()
        self.screenshot_dir = "screenshots"
        os.makedirs(self.screenshot_dir, exist_ok=True)
    
    def setup_tesseract(self):
        if os.name == 'nt':
            tesseract_path = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
            if os.path.exists(tesseract_path):
                pytesseract.pytesseract.tesseract_cmd = tesseract_path
    
    def take_screenshot(self, filename=None):
        if filename is None:
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            filename = f"screenshot_{timestamp}.png"
        
        filepath = os.path.join(self.screenshot_dir, filename)
        screenshot = ImageGrab.grab()
        screenshot.save(filepath)
        return filename
    
    def get_active_window_info(self):
        try:
            import pygetwindow as gw
            active_window = gw.getActiveWindow()
            if active_window:
                title = active_window.title
                app_name = self.detect_application(title)
                return {
                    'title': title,
                    'app': app_name,
                    'content_type': self.detect_content_type(title)
                }
        except Exception as e:
            print(f"Window error: {e}")
        
        return {'title': 'Unknown', 'app': 'Unknown', 'content_type': 'Unknown'}
    
    def detect_application(self, window_title):
        title_lower = window_title.lower()
        
        if 'chrome' in title_lower or 'browser' in title_lower or 'edge' in title_lower:
            return 'Web Browser'
        elif 'code' in title_lower or 'visual studio' in title_lower or 'pycharm' in title_lower:
            return 'Code Editor'
        elif 'word' in title_lower or 'document' in title_lower:
            return 'Microsoft Word'
        elif 'excel' in title_lower or 'spreadsheet' in title_lower:
            return 'Microsoft Excel'
        elif 'powerpoint' in title_lower or 'presentation' in title_lower:
            return 'Microsoft PowerPoint'
        elif 'pdf' in title_lower or 'acrobat' in title_lower:
            return 'PDF Reader'
        elif 'notepad' in title_lower:
            return 'Notepad'
        else:
            return window_title[:30] + '...' if len(window_title) > 30 else window_title
    
    def detect_content_type(self, window_title):
        title_lower = window_title.lower()
        
        if any(word in title_lower for word in ['code', 'programming', 'developer', 'python']):
            return 'programming code'
        elif any(word in title_lower for word in ['document', 'write', 'word']):
            return 'text document'
        elif any(word in title_lower for word in ['spreadsheet', 'excel', 'data']):
            return 'spreadsheet data'
        elif any(word in title_lower for word in ['browser', 'web', 'chrome', 'edge']):
            return 'web browsing'
        elif any(word in title_lower for word in ['email', 'outlook', 'gmail']):
            return 'email messages'
        else:
            return 'general content'
    
    def extract_text_from_screen(self):
        try:
            screenshot = pyautogui.screenshot()
            screenshot_np = np.array(screenshot)
            screenshot_cv = cv2.cvtColor(screenshot_np, cv2.COLOR_RGB2BGR)
            gray = cv2.cvtColor(screenshot_cv, cv2.COLOR_BGR2GRAY)
            _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)
            text = pytesseract.image_to_string(thresh)
            return text.strip()
        except Exception as e:
            return f"OCR error: {str(e)}"
    
    def analyze_screen_content(self):
        try:
            window_info = self.get_active_window_info()
            screen_text = self.extract_text_from_screen()
            
            analysis = f"You're using {window_info['app']}. "
            
            if window_info['content_type'] == 'programming code':
                analysis += "I can see you're working with programming code. "
            elif window_info['content_type'] == 'text document':
                analysis += "You're editing a text document. "
            elif window_info['content_type'] == 'web browsing':
                analysis += "You're browsing the web. "
            elif window_info['content_type'] == 'email messages':
                analysis += "You're checking emails. "
            
            if screen_text and len(screen_text) > 20 and not screen_text.startswith('OCR error'):
                lines = [line for line in screen_text.split('\n') if len(line.strip()) > 5]
                if lines:
                    preview = lines[0][:150] + "..." if len(lines[0]) > 150 else lines[0]
                    analysis += f"I can see text like: {preview}"
                else:
                    analysis += "The screen contains images or minimal text."
            else:
                analysis += "The screen doesn't contain readable text."
            
            return analysis
        except Exception as e:
            return f"Screen analysis failed: {str(e)}"