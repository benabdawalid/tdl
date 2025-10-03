import requests
import os
from dotenv import load_dotenv

load_dotenv()

MANUS_API_KEY = os.getenv("MANUS_KEY")
NGROK_URL = os.getenv("NGROK_URL")

def create_task(prompt, mode="speed"):
    url = "https://api.manus.ai/v1/tasks"
    headers = {
        "accept": "application/json",
        "content-type": "application/json",
        "API_KEY": f"{MANUS_API_KEY}"
    }
    data = {
        "prompt": prompt,
        "mode": mode
    }
    
    response = requests.post(url, json=data, headers=headers)
    return response.json()

def get_task_result(task_id):
    url = f"https://api.manus.ai/v1/tasks/{task_id}"
    headers = {
        "accept": "application/json",
        "API_KEY": f"{MANUS_API_KEY}"
    }
    
    response = requests.get(url, headers=headers)
    return response.json()

def create_webhook(webhook_url):
    """Create a webhook for Manus events"""
    url = "https://api.manus.ai/v1/webhooks"
    headers = {
        "accept": "application/json",
        "content-type": "application/json",
        "API_KEY": f"{MANUS_API_KEY}"
    }
    data = {
        "webhook": {
            "url": webhook_url
        }
    }
    
    response = requests.post(url, json=data, headers=headers)
    return response.json()

def delete_webhook(webhook_id):
    """Delete a webhook"""
    url = f"https://api.manus.ai/v1/webhooks/{webhook_id}"
    headers = {
        "accept": "application/json",
        "API_KEY": f"{MANUS_API_KEY}"
    }
    
    response = requests.delete(url, headers=headers)
    return response.json()

def register_webhooks():
    """Register webhooks for task_created and task_stopped events"""
    if not NGROK_URL:
        print("Error: NGROK_URL not set in .env file")
        return None
    
    # Register task_created webhook
    task_created_url = f"{NGROK_URL}/webhooks/task-created"
    created_webhook = create_webhook(task_created_url)
    print(f"Task Created Webhook: {created_webhook}")
    
    # Register task_stopped webhook  
    task_stopped_url = f"{NGROK_URL}/webhooks/task-stopped"
    stopped_webhook = create_webhook(task_stopped_url)
    print(f"Task Stopped Webhook: {stopped_webhook}")
    
    return {
        "task_created": created_webhook,
        "task_stopped": stopped_webhook
    }

# Example usage
if __name__ == "__main__":
    # First, register webhooks (do this once)
    print("Registering webhooks...")
    # webhooks = register_webhooks()
    
    # if webhooks:
    print("Webhooks registered successfully!")

    # Create task
    task_response = create_task("Guess my favorite football team. Respond without any further question.")
    print("Task created:", task_response)

    # Get task result using task_id
    task_id = task_response.get("task_id")
    print("task id:", task_id)

    print("\nWebhook server should receive notifications for this task.")
    print("Check your FastAPI server logs for webhook events!")
    # else:
    #     print("Failed to register webhooks. Check your NGROK_URL in .env file.")

