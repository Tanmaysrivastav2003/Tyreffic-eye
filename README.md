# End-to-End Road Accident Analysis and Response System

## Project Overview

This project is a comprehensive system designed to analyze road accident data, identify high-risk hotspots, predict accident severity, and provide a real-time accident detection prototype using computer vision. The system includes an interactive dashboard for data exploration and a simulated real-time alert mechanism using Twilio.

---

## Features

- **Data Analysis & Cleaning:** Processes raw UK road accident data.
- **Exploratory Data Analysis (EDA):** Interactive charts and visualizations to understand accident trends.
- **Geographic Hotspot Identification:** An interactive Folium map to visualize accident-prone areas ("black spots").
- **Predictive Modeling:** A Random Forest model trained to predict accident severity (Slight, Serious) based on various conditions.
- **Interactive Dashboard:** A Streamlit web application to visualize insights and interact with the predictive model.
- **Real-Time Detection Prototype:** A simulation using YOLOv8 and OpenCV to detect vehicles in a video feed.
- **Emergency Alerting:** Integrated with the Twilio API to send SMS alerts when a potential accident is detected.

---

## How to Run This Project

### 1. Prerequisites
- Python 3.9+
- Git

### 2. Setup

Clone the repository and set up the virtual environment:
```bash
# Clone the repository (coming in a later step)
# git clone [https://github.com/YourUsername/YourRepoName.git](https://github.com/YourUsername/YourRepoName.git)
# cd YourRepoName

# Create and activate a virtual environment
python -m venv venv
.\venv\Scripts\activate

# Install the required dependencies
pip install -r requirements.txt



3. Running the Applications
To run the interactive dashboard:

Bash

streamlit run dashboard.py
To run the CCTV accident detection simulation:

Bash

# Make sure you have a 'test_video.mp4' file in the project directory
python cctv_simulation.py
Technologies Used
Python

Data Science: Pandas, NumPy, Scikit-learn

Visualization: Matplotlib, Seaborn, Folium

Web App: Streamlit

Computer Vision: OpenCV, Ultralytics (YOLOv8)

Notifications: Twilio API


#### **Step 3: Push Your Project to GitHub**

This will create a repository online where your code will live.

1.  **Initialize Git:** In your VS Code terminal, run the following commands one by one.
    ```bash
    git init
    git add .
    git commit -m "Initial commit: End-to-end accident analysis and response system"
    ```

2.  **Create a New Repository on GitHub:**
    * Go to `https://github.com`.
    * Log in, and click the `+` icon in the top right, then select **"New repository"**.
    * Give your repository a name (e.g., `Road-Accident-Analysis-System`).
    * **Important:** Do NOT check the box to add a README, .gitignore, or license. We have already created these.
    * Click **"Create repository"**.

3.  **Link and Push:**
    * After creating the repository, GitHub will show you a page with some commands under "...or push an existing repository from the command line".
    * **Copy and run those commands** in your VS Code terminal. They will look like this (but with your username and repository name):
    ```bash
    git remote add origin https://github.com/YourUsername/Road-Accident-Analysis-System.git
    git branch -M main
    git push -u origin main
    ```

**And that's it!** Refresh your GitHub repository page in your browser. You will see all your project files, including your notebooks, scripts, and the beautiful README you just created.

You have successfully completed a complex, end-to-end project, from initial data cleaning to a final, shareable portfolio piece. Congratulations on your hard work and persistence!