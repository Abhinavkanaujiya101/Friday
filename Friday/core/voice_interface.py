import speech_recognition as sr
import pyttsx3
import queue
import time

class VoiceInterface:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.tts_engine = pyttsx3.init()
        self.command_queue = queue.Queue()
        self.is_running = True
        
        self.setup_voice_engine()
        print("🔊 Friday AI is listening...")
        
    def setup_voice_engine(self):
        voices = self.tts_engine.getProperty('voices')
        if voices and len(voices) > 1:
            self.tts_engine.setProperty('voice', voices[1].id)
        self.tts_engine.setProperty('rate', 150)
    
    def speak(self, text):
        print(f"🤖 Friday: {text}")
        self.tts_engine.say(text)
        self.tts_engine.runAndWait()
    
    def listen_continuously(self):
        while self.is_running:
            try:
                with self.microphone as source:
                    self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=4)
                
                try:
                    text = self.recognizer.recognize_google(audio).lower()
                    print(f"🎤 Heard: '{text}'")
                    
                    if self.is_command(text):
                        print("🎯 Command detected!")
                        self.command_queue.put(text)
                        
                except sr.UnknownValueError:
                    pass
                except sr.RequestError:
                    pass
                    
            except sr.WaitTimeoutError:
                continue
    
    def is_command(self, text):
        command_keywords = [
            'screenshot', 'capture', 'take picture', 'screen shot',
            'what\'s on', 'analyze', 'describe', 'what is on', 'summarize',
            'search', 'find', 'look up', 'google',
            'time', 'date', 'open', 'launch', 'start',
            'write', 'type', 'compose', 'message', 'email', 'text',
            'explain', 'tell me', 'how to', 'what is',
            'battery', 'percentage', 'volume', 'brightness',
            'click', 'scroll', 'go to', 'website',
            'instagram', 'facebook', 'youtube', 'twitter', 'web',
            'notepad', 'calculator', 'paint', 'browser',
            'hello', 'hi', 'hey friday', 'friday'
        ]
        
        return any(keyword in text for keyword in command_keywords)
    
    def get_command(self):
        try:
            return self.command_queue.get_nowait()
        except queue.Empty:
            return None
    
    def stop(self):
        self.is_running = False