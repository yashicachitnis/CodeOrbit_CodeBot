# CodeBot -- AI Chatbot

CodeBot is a beginner-friendly, desktop-based chatbot application built
with Python. It provides a simple graphical interface for chatting,
exploring common topics, and using helpful built-in tools.

## Features

-   Chat with CodeBot using a rule-based response system
-   Start new conversations and view chat history
-   Save conversation history locally using SQLite
-   Choose from different interface themes
-   Use the built-in calculator
-   Access suggested questions and help information
-   Configure available settings, including sound or microphone options
    where supported

## Technologies Used

-   **Python 3** -- application logic
-   **Tkinter** -- graphical user interface (GUI)
-   **SQLite** -- local conversation-history storage
-   **Python standard libraries** -- supporting application features

## Project Structure

The main application file is:

``` text
chatbot_fixed.py
```

The application may create a local database file named
`codebot_history.db` to store chat history. Keep this file in the
project folder if you want to retain your saved conversations.

## Setup Instructions

### 1. Install Python

Install Python 3 on your computer. Python 3.12 or a compatible newer
version is recommended.

During installation on Windows, select **Add Python to PATH** if that
option is shown.

### 2. Download the project

Clone the repository:

``` bash
git clone (YOUR_GITHUB_REPOSITORY_URL](https://github.com/yashicachitnis/CodeOrbit_CodeBot/edit/main/README.md)
```

Or download the repository as a ZIP file from GitHub and extract it.

### 3. Open the project folder

Open Command Prompt or PowerShell in the extracted project folder.

### 4. Run CodeBot

On Windows, run:

``` bash
py chatbot_fixed.py
```

On macOS or Linux, run:

``` bash
python3 chatbot_fixed.py
```

If the project uses optional packages for features such as microphone
input, install the packages required by the source code before using
those features.

## Usage

1.  Launch the application using the command above.
2.  Open the chat screen and type a message.
3.  Press **Send** to receive a response.
4.  Explore the available themes, chat history, calculator, and
    settings.
5.  Your conversations are stored locally in the SQLite database when
    that feature is enabled.

## GitHub Repository

**Repository link:** https://github.com/yashicachitnis/CodeOrbit_CodeBot/edit/main/README.md


> GitHub repository before submitting the project.

## Internship

This project is prepared as part of the **CodeOrbit Tech Artificial
Intelligence (AI) Internship**.

**Hashtags:** #CodeOrbitTech #Internship
