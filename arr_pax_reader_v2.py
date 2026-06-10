import pandas as pd
from bs4 import BeautifulSoup

def add_flight_data(fl_number,pax,data):
    data["Flight_Number"].append(fl_number)
    data["Pax"].append(pax)

def extract_data(html_str):
        
    soup = BeautifulSoup(html_str,"html.parser")

    lines_tr = soup.find_all("tr")

    table = []
    for tr in lines_tr:
        cells = tr.find_all(["td","th"])
        line = [cell.get_text(strip=True) for cell in cells]
        table.append(line)

    return(table)

def transfer(html_str):
    
    html_data = extract_data(html_str)
    for _ in range(11):
        html_data.pop(0)
    date = html_data[0][6].replace("/", "-")
    for _ in range(5):
        html_data.pop(0)
    
    data = {
        "Flight_Number": [],
        "Pax": []
        }
    
    pending = []

    for i in range(len(html_data)-4):
        fl_number = html_data[i][0]
        pax = html_data[i][4]
        if fl_number[-1]=='C':
            pending.append([fl_number,pax])
        else:
            add_flight_data(fl_number,pax,data)

    for elt in pending:
        if elt[0][:-1] in data["Flight_Number"]:
            #print("Rejected : "+elt[0])
            i=0
        else:
            #print("Added after verification : "+elt[0])
            add_flight_data(elt[0],elt[1],data)

    #print(data["Flight_Number"])

    df = pd.DataFrame(data)

    name = "ARR_PaxCounts_"+date+".xlsx"

    return df,name
