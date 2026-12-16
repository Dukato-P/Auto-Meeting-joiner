# put the meeting link here inside the ""
#ex:  link_here = https://teams.microsoft.com/example"
link_here = ""


# put the meeting legth here in secs as number, the defualt is one hour 
#ex: length_of_meeting_here  = 4200     (1 hour and 10 min)
length_of_meeting_here  = 4200

# put when the meeting begins in 24-hour form
#ex: meeting_starting_hour = 13     (means 1pm)
meeting_starting_hour = 12

#keep only the days your meeting happens in
days_of_meeting = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat" ]













from playwright.sync_api import sync_playwright
import pyautogui as ptg
import numpy as np
import easyocr
import time
import cv2


def main():

    while True:
        if time.strftime("%a", time.localtime()) not in days_of_meeting:
            break
        
        if time.localtime()[3] == meeting_starting_hour or  time.localtime()[3] == meeting_starting_hour-1 and time.localtime()[4] >= 55:
            link_to_app(link_here)
            meeting_opener()
            meeting_closer(length_of_meeting_here)
            break
        else:
            time.sleep(5*60)








    

def link_to_app(link):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
                
        pageb = browser.new_context()
        
        pageb.grant_permissions(["microphone"])

        page = pageb.new_page()
        
        page.goto(link)


        time.sleep(1)  

        screen = np.array(ptg.screenshot())

        reader = easyocr.Reader(['en'])

        listed = reader.readtext(screen)

        loc = []

        for match in listed:
            if match[1].lower() == "Open Microsoft Teams".lower():
                loc = match[0]
                break

        ptg.moveTo(((loc[0][0]+loc[1][0])/2), ((loc[0][1]+loc[2][1])/2))
        
        ptg.click()

        time.sleep(2)

        browser.close()


def meeting_opener():
    
    time.sleep(3)
    reader = easyocr.Reader(['en'])
    
    listed = reader.readtext(np.array(ptg.screenshot()))

    loc = []

    for match in listed:
                if match[1].lower() == "Join now".lower():
                    loc = match[0]
                    break

    ptg.moveTo(((loc[0][0]+loc[1][0])/2), ((loc[0][1]+loc[2][1])/2))

    ptg.click()


def meeting_closer(length = 4200):
    time.sleep(length)
    
    reader = easyocr.Reader(['en'])
    
    listed = reader.readtext(np.array(ptg.screenshot()))

    loc = []
    
    for match in listed:
        if match[1].lower() == "Leave".lower():
            loc = match[0]
            break

    ptg.moveTo(((loc[0][0]+loc[1][0])/2), ((loc[0][1]+loc[2][1])/2))

    ptg.click()

    




        





if __name__ == "__main__":
    main()
