# Gmail Automation - Ping Pong Club

This Python script automates the process of sending personalized reminder emails to club members using data from a CSV file.

# Prerequisites

Before running this script, ensure you have the following:
- Python installed.
- A Gmail account with an App Password generated (standard passwords will not work due to 2FA).
- As always, I would reccommend to use a virtual environment

# Setup & Installation

1.Clone the repository:
   git clone <your-repository-url>
   cd Gmail_Automation

2.Create and activate a virtual environment:
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate

3.Install dependencies:
    pip install -r requirements.txt

4.Environment Variables: Create a file named .env in the root directory and add your Gmail address and the App Password:
    EMAIL_ADDRESS=your-email@gmail.com
    PASSWORD=your-16-character-app-password

5.Data Preparation: Create a members.csv in the root folder. The script expects the following format (Name, Email) without a header row:
    Diego Zalles, diegozalles@example.com
    John Doe, johndoe@example.com
    
# Usage

Once everything is configured, run the script using the following command:
    python email_send.py