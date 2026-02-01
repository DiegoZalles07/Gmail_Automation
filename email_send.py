import smtplib
import os
import csv
from dotenv import load_dotenv

#load sensitive information
load_dotenv()
EMAIL_ADDRESS = os.getenv('EMAIL_ADDRESS')
PASSWORD = os.getenv('PASSWORD')
#subject of email
subject = "Reminder: Table Tennis Club Meeting Tomorrow!"

#read the csv file with the members name and email
with open('members.csv', 'r') as file:
    reader = csv.DictReader(file, fieldnames=['Name', 'Email'])

    #for each member generates a custom email
    for row in reader:
        receipient = row["Email"]
        name = row['Name']
        msg = f'''Subject:{subject} \n\nHey {name}, \n\nI'm writing to remind you that our next club meeting is happening tomorrow, Friday, from 5:00 PM to 7:00 PM.\n\nWe'll be playing some ping pong and getting to know our newest members. It's a great opportunity to relax after a busy week and make some new friends in a casual setting.\n\nWhether you're a seasoned pro or have never played before, everyone is welcome!\nQuick Details:
        - When: Tomorrow (Friday)
        - Time: 5:00 PM - 7:00 PM
        - Where: Ping Pong tables next to STIL.
        - Activity: Ping Pong & Socializing\nWe look forward to seeing you all there!\n\nBest regards,\nClub's President
        '''

        #sends the custom email
        with smtplib.SMTP('smtp.gmail.com', 587) as server: 
            #secure conection
            server.ehlo()
            server.starttls()
            server.ehlo()

            #send email
            server.login(EMAIL_ADDRESS, PASSWORD)
            server.sendmail(EMAIL_ADDRESS, receipient, msg)