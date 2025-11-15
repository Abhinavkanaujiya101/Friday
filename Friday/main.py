import time
import threading
from core.voice_interface import VoiceInterface
from core.command_processor import CommandProcessor
from modules.screen_analyzer import ScreenAnalyzer
from modules.automation import AutomationManager

class FridayAI:
    def __init__(self):
        print("🚀 Friday AI Started")
        self.screen_analyzer = ScreenAnalyzer()
        self.automation = AutomationManager()
        self.voice_interface = VoiceInterface()
        self.command_processor = CommandProcessor(self.screen_analyzer, self.automation)
        self.is_running = True
        
    def start(self):
        print("🎯 Ready for commands...")
        
        voice_thread = threading.Thread(target=self.voice_interface.listen_continuously)
        voice_thread.daemon = True
        voice_thread.start()
        
        self.main_loop()
    
    def main_loop(self):
        while self.is_running:
            command = self.voice_interface.get_command()
            if command:
                print(f"🔄 Processing: {command}")
                response = self.command_processor.process_command(command)
                self.voice_interface.speak(response)
                print("✅ Ready for next command...")
            time.sleep(0.1)
    
    def stop(self):
        self.is_running = False
        self.voice_interface.stop()
        print("🛑 Friday AI stopped")

def main():
    assistant = FridayAI()
    try:
        assistant.start()
    except KeyboardInterrupt:
        print("\n👋 Shutting down...")
        assistant.stop()

if __name__ == "__main__":
    main()