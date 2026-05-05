Elderly Monitoring System
📌 Project Overview

The Elderly Monitoring System is a full-stack application designed to support elderly individuals living alone and enable community workers to monitor their health and safety in real time.

The system provides:

User authentication (Elderly & Staff roles)
Health data recording (heart rate & blood pressure)
Emergency SOS alerts
Fall detection module
Communication system (chat interface)
Centralized alert logging system
🎯 Key Features
👵 Elderly Users
Register and login securely
Submit health data manually (heart rate & blood pressure)
Trigger SOS emergency alerts
Receive system feedback on health status
👨‍⚕️ Community Staff
Monitor elderly user alerts
View health history and logs
Receive emergency notifications
Communicate with elderly users via chat
🧠 System Modules
1. Authentication System
Sign up and login functionality
Role-based access control (elderly / staff)
2. Monitoring Interface
SOS emergency button
Manual health data entry:
Heart rate (BPM)
Blood pressure (systolic/diastolic)
Automatic health warnings when values exceed safe thresholds
3. Health Interface
Fall detection simulation module
Logs fall incidents into the alert system
4. Information Interface
Displays all system alerts
Stores:
SOS events
Health alerts
Fall detection records
5. Chat System
Real-time message exchange between users
Message history storage in database
🛠️ Technologies Used
Python
Streamlit (Frontend UI)
SQLite (Database)
Pandas (Data handling)
datetime module (timestamps)
🗄️ Database Structure
Users Table
id
username
password
role
Alerts Table
id
user
type
message
timestamp
Chat Table
id
sender
receiver
message
timestamp
🚀 How to Run the Project
1. Install dependencies
pip install streamlit pandas
2. Run the application
streamlit run app.py
3. Access in browser
http://localhost:8501
⚠️ Important Notes
Health data is entered manually (no external hardware integration yet)
Fall detection module is simulated and designed for future ML integration
Location tracking and IoT sensor integration are planned future enhancements
📈 Future Improvements
Integration with IoT devices (STM32, wearable sensors)
Real-time data streaming from health devices
Machine learning-based fall detection model
GPS tracking system (optional and privacy-controlled)
Push notifications and mobile app version
Data visualization dashboards (charts & analytics)