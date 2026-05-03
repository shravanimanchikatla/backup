# VOLUNAI - Intelligent Volunteer Coordination

I have successfully finished building your AI-powered web platform! The application is fully integrated with Flask, MySQL, and the Google Gemini API.

## What Was Built

### 1. Modern Design System
We implemented a sleek, dark-mode aesthetic with "glassmorphism" effects, smooth hover animations, and vibrant accent colors to make the app feel incredibly premium.

### 2. Authentication
Volunteers and NGO Organizers can now securely sign up and log in. The system distinguishes between the two roles to show them the correct dashboard.

### 3. AI Processing Pipeline
When an organizer inputs messy, unstructured field notes into their dashboard, the app automatically calls the **Gemini 2.5 API**. The AI reads the text and extracts:
- A concise title and description.
- The location of the emergency.
- The specific skills required (e.g., Medical, Carpentry).
- An urgency score from 1 to 10.

### 4. Bulk File Uploads
Organizers can upload entire files containing field data. The system automatically reads the text from the files using Python libraries (pandas, PyPDF2) and sends it to the AI. 
**Supported Formats:**
- `.xlsx` / `.xls` (Excel Spreadsheets)
- `.csv` (Comma Separated Values)
- `.pdf` (Scanned Documents)
- `.txt` (Raw Text Notes)

When you upload a file with multiple problems, the AI automatically creates **multiple separate tasks** on your dashboard!

### 5. Smart Matching & Task Assignment
- **Volunteer Matching:** When volunteers log in, the system compares the skills they listed during sign-up with the required skills of all open tasks. It separates tasks into "Matched For You" and "Other Open Tasks".
- **Claiming Tasks:** Volunteers can click **"Accept Task"** on any urgent problem. This updates the database, removes the task from the public feed, and assigns it to them!
- **Task Completion (NEW!):** Volunteers can click **"Mark Completed"** on their active tasks to close them out.
- **Organizer Oversight:** Organizers now have a dedicated **"View All Tasks"** page where they can see every single task in the system, its urgency, and its current status (Open, Assigned, Completed).
- **Volunteer Roster (NEW!):** Organizers have a dedicated dashboard to view every registered volunteer in the system along with their declared skills.

### 6. Advanced AI & Gamification (Phase 4)
- **AI Situation Briefing:** Organizers can click "Generate AI Briefing" on their dashboard. Gemini reads all current open tasks and writes a 2-3 paragraph strategic summary of the entire city's crisis state.
- **Community Leaderboard:** A global leaderboard tracks volunteer engagement. Volunteers earn points equal to the urgency score of every task they successfully complete!

### 7. Automation & Interactive Maps (Phase 6)
- **Auto-Assignment Engine:** When an Organizer uploads a report, the AI extracts tasks and the system **instantly maps them** to the best available volunteer in that location. "Best" is defined as the volunteer with the highest points on the leaderboard!
- **Interactive Crisis Map:** The "View All Tasks" page now features a beautiful, dark-themed interactive map using **Leaflet.js**. It plots every task in the city with color-coded markers (Red for urgent, Green for completed, Blue for assigned).
- **Personalized Profiles:** Users now have a dedicated Profile page to manage their location, skills, and availability status.

### 8. Full Administrative Control (Phase 7)
- **Volunteer Tracking:** The "View All Tasks" table now shows the **Name** of the volunteer assigned to each job.
- **Task Management:** Organizers now have **Delete** (🗑️) and **Unassign** (🔓) buttons. If a volunteer is inactive, you can instantly put the task back in the open pool.
- **Volunteer Flexibility:** Volunteers can now **Release** a task if they can no longer complete it, ensuring tasks don't get "stuck."
- **Bulk Cleanup:** A single button for Organizers to clear out all "Completed" tasks in one click.

1. **Test the Organizer View:**
   Log into your Organizer account, click **"View All Tasks"** on the left menu, and you will see a beautiful table of all the tasks the AI created from your sample files earlier.

2. **Test the Volunteer Flow:**
   Log out, and **Sign Up** again, but this time choose **"Volunteer"**. Enter skills like "Medical, Carpentry". 
   When you log in, you will see the smart dashboard grouping tasks based on your skills! Click "Accept Task" to see it move to your active tasks!
