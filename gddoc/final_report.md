# VOLUNAI: Project Implementation & Technology Report

## 1. Project Overview
**VOLUNAI** is an AI-powered emergency coordination platform designed to automate the transition from raw disaster data to coordinated volunteer action. It solves the critical "coordination lag" during disasters by using Generative AI to parse field reports and intelligently assign tasks to available responders in real time.

---

## 2. Core Implementation Phases

### A. AI-Driven Report Ingestion
We implemented a system where Organizers can upload reports in various formats (Excel, PDF, CSV, TXT). The system sends this raw data to the **Google Gemini 1.5 API**, which extracts:
- **Tasks:** Categorized titles and descriptions.
- **Location:** The specific area of the emergency.
- **Urgency:** A calculated score from 1-10 based on situational danger.
- **Skills Needed:** Required expertise (e.g., Medical, Rescue, Supplies).

### B. Intelligent Auto-Assignment Engine
We built a matching logic that automatically assigns tasks the moment they are created. The engine:
1. Scans for volunteers who are currently "Available."
2. Matches them based on a case-insensitive location string.
3. If multiple volunteers match, it selects the one with the highest **Leaderboard Points** to ensure high-priority tasks go to experienced responders.

### C. Real-Time Crisis Visualization (Interactive Map)
We integrated **Leaflet.js** to provide a geographical "Single Source of Truth."
- Every task is plotted as a color-coded marker on a premium dark-themed map.
- **Red:** Urgent/Open | **Blue:** Assigned | **Green:** Completed.
- Clicking a marker reveals a popup with full task details and status.

### D. Real-Time Alerting & Audio Pings
Using **WebSockets (SocketIO)**, we implemented a push-notification system.
- When a task is assigned, the volunteer's browser receives an instant "Toast" notification.
- An **audio "Ping"** sound is triggered to ensure the volunteer is alerted even if they aren't looking at the screen.

### E. Gamified Leaderboard & Impact Tracking
We implemented a point-based system where volunteers earn points equal to the urgency score of every task they complete. This is visualized on a community leaderboard to drive long-term engagement.

---

## 3. Technology Stack: Roles & Responsibilities

| Technology | Role in VOLUNAI | Why it was used? |
|---|---|---|
| **Python / Flask** | **The Backbone** | Handles the server logic, routing, user sessions, and connects all other components. |
| **Google Gemini 1.5** | **The Brain** | Performs the complex task of "understanding" messy human reports and turning them into data. |
| **MySQL** | **The Memory** | Securely stores all user profiles, historical reports, and active task statuses. |
| **SQLAlchemy** | **The Translator** | Allows the Python code to talk to the MySQL database using easy-to-read objects instead of raw SQL. |
| **Flask-SocketIO** | **The Messenger** | Provides the "live line" for real-time alerts without requiring the user to refresh their browser. |
| **Leaflet.js** | **The Eyes** | Powers the interactive map, allowing organizers to see the entire crisis zone geographically. |
| **Pandas / PyPDF2** | **The Librarian** | Reads raw data from Excel sheets and PDF documents so the AI can process them. |
| **HTML / CSS (Glassmorphism)** | **The Face** | Creates the premium, dark-mode visual aesthetic that makes the platform feel professional and modern. |

---

## 4. Conclusion
The implementation of **VOLUNAI** transforms disaster response from a manual, reactive process into an automated, proactive one. By combining the reasoning power of **Generative AI** with the speed of **WebSockets** and **Geospatial mapping**, the project provides a scalable solution for emergency coordination that can save lives by saving time.
