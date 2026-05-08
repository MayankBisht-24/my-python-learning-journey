from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer

# Create PDF file
file_path = "/mnt/data/Sem2_Study_Timetable.pdf"
doc = SimpleDocTemplate(file_path, pagesize=A4)
styles = getSampleStyleSheet()

# Title
elements = []
elements.append(Paragraph("<b>Mayank's Semester 2 Study Timetable (Mon-Sat)</b>", styles["Title"]))
elements.append(Spacer(1, 12))

# Table data
data = [
    ["Time", "Activity"],
    ["8:00 – 8:30 AM", "Wake up, freshen up, breakfast"],
    ["8:30 – 9:00 AM", "Stretch/walk + plan the day"],
    ["9:00 – 10:30 AM", "Data Structures Using C (theory + coding)"],
    ["10:30 – 10:45 AM", "Short break"],
    ["10:45 – 12:00 PM", "Operating System Concepts"],
    ["12:00 – 12:30 PM", "Bath break"],
    ["12:30 – 1:30 PM", "Software Engineering and Modeling"],
    ["1:30 – 2:15 PM", "Lunch"],
    ["2:15 – 3:15 PM", "Individual Excellence and Social Dynamics"],
    ["3:15 – 3:30 PM", "Short break"],
    ["3:30 – 4:15 PM", "Environmental Studies"],
    ["4:15 – 5:15 PM", "Revision/Practice Hour"],
    ["5:15 – 5:30 PM", "Snack + prep for gym"],
    ["5:30 – 8:00 PM", "Gym"],
    ["8:00 – 8:45 PM", "Dinner + relax"],
    ["8:45 – 10:00 PM", "Revision or DSA/OS practice"],
    ["10:00 – 11:00 PM", "Python Learning"],
    ["11:00 – 11:15 PM", "Wind down + plan next day"]
]

# Create table
table = Table(data, colWidths=[120, 360])
style = TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.lightblue),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
    ('GRID', (0, 0), (-1, -1), 1, colors.black),
])

table.setStyle(style)
elements.append(table)

doc.build(elements)
file_path
