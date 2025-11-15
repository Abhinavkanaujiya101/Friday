import re
import datetime
import webbrowser
import os
import psutil
from config.api_keys import OPENAI_API_KEY  # ADD THIS
import openai  # ADD THIS

class CommandProcessor:
    def __init__(self, screen_analyzer, automation_manager):
        self.screen_analyzer = screen_analyzer
        self.automation = automation_manager
        # ADD GPT CLIENT
        self.gpt_client = openai.OpenAI(api_key=OPENAI_API_KEY)
    
    def process_command(self, command):
        print(f"🔄 Processing: {command}")
        command_lower = command.lower()
        
        # Your existing command handling...
        if any(word in command_lower for word in ['screenshot', 'capture', 'take picture']):
            return self.handle_screenshot(command)
        elif any(word in command_lower for word in ['what\'s on', 'analyze', 'describe screen']):
            return self.handle_screen_analysis(command)
        # ... (all your existing commands)
        
        # ADD THIS NEW SECTION AT THE END
        else:
            return self.handle_gpt_command(command)  # GPT fallback for unknown commands
    
    # ADD THIS NEW METHOD
    def handle_gpt_command(self, command):
        """Handle complex or unknown commands with GPT-4"""
        try:
            response = self.gpt_client.chat.completions.create(
                model="gpt-3.5-turbo",  # Use gpt-4 if you have access
                messages=[
                    {"role": "system", "content": "You are Friday AI, a helpful desktop assistant. Keep responses short and actionable."},
                    {"role": "user", "content": command}
                ],
                max_tokens=150
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"I can help with screenshots, searches, opening apps, and more. What would you like me to do?"