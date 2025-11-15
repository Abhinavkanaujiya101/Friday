import json
import os

class ContextManager:
    def __init__(self):
        self.context_file = "context.json"
        self.conversation_history = []
        self.user_preferences = {}
        self.load_context()
    
    def load_context(self):
        if os.path.exists(self.context_file):
            try:
                with open(self.context_file, 'r') as f:
                    data = json.load(f)
                    self.conversation_history = data.get('conversation_history', [])
                    self.user_preferences = data.get('user_preferences', {})
            except:
                self.conversation_history = []
                self.user_preferences = {}
    
    def save_context(self):
        data = {
            'conversation_history': self.conversation_history[-50:],
            'user_preferences': self.user_preferences
        }
        try:
            with open(self.context_file, 'w') as f:
                json.dump(data, f)
        except:
            pass
    
    def add_conversation(self, user_input, ai_response):
        self.conversation_history.append({
            'user': user_input,
            'ai': ai_response,
            'timestamp': os.times().elapsed
        })
        self.save_context()
    
    def get_recent_context(self, max_items=5):
        return self.conversation_history[-max_items:]