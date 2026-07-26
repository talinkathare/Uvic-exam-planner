from bs4 import BeautifulSoup
import requests
class Exam:
    def __init__(self,name,sections,date,format,location,invigilator):
        self.name = name
        self.sections = sections
        self.date_time = date
        self.format =format
        self.location = location
        self.invigilator = invigilator

with open("index.html", "r", encoding="utf-8") as file:
    database ={}
    
    url ="https://www.uvic.ca/students/academics/final-exams/exam-schedule/index.php"
    results = requests.get(url)
    doc = BeautifulSoup(results.text, "html.parser")
    # Find a single exam
    #exam = doc.find("span", class_="exam-name")
    #print(exam.text)  # Output: "BME 452"

    # Find ALL exams on the page
    i = 0
    
    exam_items = doc.find_all("li", class_="list-group-item filtered__item")
    for item in exam_items:
        name = item.find("span", class_="exam-name").text
        sections = item.find("span", class_="exam-section").text
        date_label = item.find("span", class_="exam-label", string="Date & time: ")
        date_time = date_label.find_next("span").text
        formattext = item.find("span", class_="exam-label", string="Exam format: ")
        format = formattext.find_next("span").text
        locationtext = item.find("span", class_="exam-label", string="Location: ")
        location = locationtext.find_next("span").text
        Inv = item.find("span", class_="exam-label", string="Invigilator(s): ")
        invigilator = Inv.find_next("span").text if Inv else "N/A"
        exam = Exam(name, sections, date_time, format, location, invigilator)
        database[name] = exam
        

    print(database['BME 452'].date_time)  
        

    
    


