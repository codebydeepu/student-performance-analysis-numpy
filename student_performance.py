import numpy as np 

#Create DataSet of 100 student 
np.random.seed(32)
student = 100
marks = np.random.randint(30,100,(student,5))
subjects = ["Math","Physics","Chemistry","English","Computer"]

#Finding Average of each Subject
avg = np.mean(marks , axis=0).round(2)
x = np.column_stack((subjects , avg))
print(f"This is the Average marks in each subject \n{x}")

#Finding Overall class Average
class_avg = np.mean(marks ).round(2)
print(f"\n{class_avg} is the Average of overall class ")

#Finding the highest and lowest marks in each subject.
highest_marks = np.max(marks , axis=0).round(2)
lowest_marks = np.min(marks , axis=0).round(2)
a = np.column_stack((subjects , highest_marks))
b = np.column_stack((subjects , lowest_marks))
print(f"\nThis is the Highest marks in each subject \n{a}")
print(f"\nThis is the Lowest marks in each subject \n{b}")

#Finding Which subject has the highest average score?
highest_avg_marks = np.max(avg)
highest_index = np.argmax(avg)
highest_avg = subjects[highest_index]

print(f"\n{highest_avg} subject has highest average score  : {highest_avg_marks}")

#Finding Which subject is most difficult (lowest average)?
Lowest_avg_marks = np.min(avg)
Lowest_index = np.argmin(avg)
Lowest_avg = subjects[Lowest_index]

print(f"{Lowest_avg} subject has Lowest average score : {Lowest_avg_marks}")

#Calculating the total marks of each student.
Total_marks_each_subject = np.sum(marks , axis=0).round(2)
y = np.column_stack((subjects , Total_marks_each_subject))
print(f"\nThis is the Total marks in each subject \n{y}")

#Finding the top 5 students in the class
print("\nThis are the top 5 students in the class")
top5_indices = np.argsort(Total_marks_each_subject)[-5:][::-1]
for rank, index in enumerate(top5_indices, start=1):
    print(f"Rank {rank} - Student {index+1} | Total Marks: {Total_marks_each_subject[index]}")

#Finding the students scoring above 90 in Math.
print("This all student scored the marks above 90 in Math")
marks_math = marks[:,0]
top_math_student = np.where(marks_math > 90)[0]
for student in top_math_student:
    print(f"student {student+1} | marks: {marks_math[student]} in math")

#Counting the students who failed (<40) in any subject.
failed = np.any(marks<40, axis=1) 
failed_count = np.sum(failed)
print(f"\nTotal number of student failed in any subject : {failed_count}")

#Finding the students who passed all subjects.
passed = np.all(marks>=40 , axis=1)
passed_count = np.sum(passed)
print(f"Total number of student passed in all subject : {passed_count}\n")

#Calculating the percentage score of each student.
print("The percentage score of each student.")
Total = np.sum(marks , axis=1)
percentage = (Total/5 )
for i, p in enumerate(percentage):
    print(f"Student {i+1} Percentage: {p:.2f}%")

#Finding the students with percentage greater than 85%.
perset_greate = percentage>85
perset_greate_count = np.sum(perset_greate)
print(f"\nTotal number of students score with more than 85% percentage : {perset_greate_count}\n")

#Calculating the subject-wise pass percentage.
print('The subject-wise pass percentage.')
pass_matrix = marks>40
pass_count = np.sum(pass_matrix , axis=0)
pass_percentage = (pass_count/student)*100
for subject , percent in zip(subjects , pass_percentage):
    print(f"{subject} Pass Percentage: {percent:.2f}%")

#Finding the students who scored above the class average.
class_avg_above = np.sum(Total_marks_each_subject>class_avg)
print(f"\nTotal number of students who scored above the class average : {class_avg_above}\n")

#Identifing students strong in science (Math + Physics + Chemistry > 240).
print("This students are strong in science")
strong_sci = marks[:, :3]
total_strong_sci = np.sum(strong_sci, axis=1)
strong_sci_std = np.where(total_strong_sci > 240)[0]
for student in strong_sci_std:
    print(f"Student {student+1} Science Total: {total_strong_sci[student]}")