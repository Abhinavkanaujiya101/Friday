# modules/workflow_engine.py
import time

class WorkflowEngine:
    def __init__(self, automation):
        self.automation = automation
        self.workflows = {
            "send email": [
                "open_email",
                "click_compose", 
                "wait_for_compose",
                "fill_recipient",
                "write_subject",
                "type_body",
                "click_send"
            ],
            "research topic": [
                "open_browser",
                "search_topic",
                "summarize_first_result"
            ],
            "take notes": [
                "open_notepad",
                "wait_for_notepad",
                "type_notes"
            ]
        }
    
    def execute_workflow(self, workflow_name, parameters=None):
        """Execute a multi-step workflow"""
        steps = self.workflows.get(workflow_name.lower())
        if not steps:
            return f"Unknown workflow: {workflow_name}"
        
        print(f"🚀 Starting workflow: {workflow_name}")
        
        for step in steps:
            print(f"  ↳ Step: {step}")
            self.execute_step(step, parameters)
            time.sleep(1)  # Brief pause between steps
        
        return f"Completed workflow: {workflow_name}"
    
    def execute_step(self, step, parameters):
        """Execute individual workflow step"""
        if step == "open_email":
            self.automation.open_application("outlook")
        elif step == "open_browser":
            self.automation.open_application("chrome")
        elif step == "open_notepad":
            self.automation.open_application("notepad")
        elif step == "search_topic" and parameters:
            self.automation.web_search(parameters.get('topic', 'python'))
        elif step == "type_notes" and parameters:
            self.automation.type_text(parameters.get('notes', 'My notes...'))
        elif step == "wait_for_notepad":
            time.sleep(2)
        elif step == "wait_for_compose":
            time.sleep(2)
        # Add more steps as needed
    
    def get_available_workflows(self):
        """Return list of available workflows"""
        return list(self.workflows.keys())