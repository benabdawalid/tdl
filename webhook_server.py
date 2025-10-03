from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel
import os
from dotenv import load_dotenv
import uvicorn
from typing import Optional, Dict, Any
import json

load_dotenv()

app = FastAPI(title="Manus Webhook Server", version="1.0.0")

# Flexible webhook payload models
class WebhookPayload(BaseModel):
    event_id: Optional[str] = None
    event_type: Optional[str] = None
    task_id: Optional[str] = None
    task_title: Optional[str] = None
    task_url: Optional[str] = None
    data: Optional[Dict[str, Any]] = None

# Store for webhook events (in production, use a database)
webhook_events = []

@app.post("/webhooks/task-created")
async def handle_task_created(request: Request):
    """Handle task_created webhook events"""
    try:
        # Get raw payload to see what Manus actually sends
        body = await request.body()
        payload_text = body.decode('utf-8')
        print(f"📝 Raw Task Created Payload: {payload_text}")
        
        # Try to parse as JSON
        try:
            payload = json.loads(payload_text)
        except json.JSONDecodeError:
            payload = {"raw": payload_text}
        
        print(f"📝 Parsed Task Created: {payload}")
        
        # Store the event
        webhook_events.append({
            "event_type": "task_created",
            "raw_payload": payload,
            "timestamp": str(len(webhook_events))
        })
        
        return {"status": "success", "message": "Task created event received"}
    except Exception as e:
        print(f"Error handling task created webhook: {e}")
        return {"status": "error", "message": str(e)}

@app.post("/webhooks/task-stopped")
async def handle_task_stopped(request: Request):
    """Handle task_stopped webhook events"""
    try:
        # Get raw payload to see what Manus actually sends
        body = await request.body()
        payload_text = body.decode('utf-8')
        print(f"🛑 Raw Task Stopped Payload: {payload_text}")
        
        # Try to parse as JSON
        try:
            payload = json.loads(payload_text)
        except json.JSONDecodeError:
            payload = {"raw": payload_text}
        
        print(f"🛑 Parsed Task Stopped: {payload}")
        
        # Store the event
        webhook_events.append({
            "event_type": "task_stopped",
            "raw_payload": payload,
            "timestamp": str(len(webhook_events))
        })
        
        return {"status": "success", "message": "Task stopped event received"}
    except Exception as e:
        print(f"Error handling task stopped webhook: {e}")
        return {"status": "error", "message": str(e)}

@app.get("/webhooks/events")
async def get_webhook_events():
    """Get all received webhook events"""
    return {"events": webhook_events}

@app.get("/webhooks/events/{task_id}")
async def get_task_events(task_id: str):
    """Get webhook events for a specific task"""
    task_events = [event for event in webhook_events if event["task_id"] == task_id]
    return {"task_id": task_id, "events": task_events}

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "message": "Manus webhook server is running"}

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Manus Webhook Server",
        "endpoints": {
            "task_created": "/webhooks/task-created",
            "task_stopped": "/webhooks/task-stopped",
            "events": "/webhooks/events",
            "health": "/health"
        }
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)