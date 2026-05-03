# Phase 9: Real-time Emergency Alerts

We will bring the platform to life by adding real-time notifications. Volunteers will now get an instant alert on their screen the second a task is assigned to them!

## Goal Description
We will integrate **Flask-SocketIO** to establish a persistent connection between the server and the users, allowing us to "push" alerts without needing a page refresh.

## Proposed Changes

### 1. Backend Infrastructure (`app.py`)
- **Initialize SocketIO:** We will set up Flask-SocketIO and wrap the app.
- **Assignment Notifications:** When the `auto_assign_task` function maps a task to a volunteer, the server will instantly emit a `new_assignment` event specifically to that volunteer's connection.

### 2. Frontend Alerts (`base.html` & `static/css/style.css`)
- **Socket.io Client:** We will include the Socket.io client library.
- **Alert UI:** We will create a beautiful, glowing "Toast Notification" component that slides in from the top-right corner of the screen whenever a new alert arrives.
- **Real-time Listener:** A small script will listen for the `new_assignment` event and trigger the toast notification.

### 3. Trigger Points
- **Auto-Assignment:** "You have been assigned a new task in [Location]!"
- **Manual Acceptance:** "Success! Task added to your active list."

## User Review Required

> [!IMPORTANT]
> **Sound Effects?** Should I add a subtle "ping" sound when a new notification arrives to make it feel more urgent?
