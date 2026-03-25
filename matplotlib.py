import matplotlib.pyplot as plt

students_names = ['Sanjay', 'Priya', ' Rahul', 'Karan', 'Wasim', 'Gojo', 'Sukuna', 'Itadori', 'Toji', 'Kashime']
students_marks = [85, 90, 78, 88, 92, 95, 80, 75, 89, 91]
marks_perc=[]
for x in students_marks:
    res = (x/50)*100
    marks_perc.append(res)

    print(marks_perc)
#line chart
def marks_line_chart():
 plt.plot(students_names, students_marks)
 plt.title("Students Marks Graphs")
 plt.xlabel("Students Names")
 plt.ylabel("Students Marks")
 plt.show()

marks_line_chart()

#bar chart
def percentage_bar_chart():
    plt.bar(students_names, marks_perc)
    plt.title("Students Percentage Graph")
    plt.xlabel("Students Names")
    plt.ylabel("Students Percentage")
    plt.show()

    percentage_bar_chart()