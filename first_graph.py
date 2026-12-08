import matplotlib.pylot as plt

subjects = ['Maths', 'Stats', 'CS', 'Data']
marks = [78,85,72,90]

plt.bar(subjects,marks,color = 'blue')
plt.title('My Marks - Future Data Analyst')
plt.ylabel('Marks (%)')
plt.show()