import os 
import csv
rows=[[1,2,3,4],[1,2,3,4,5],[1,2,3,4,5]]
text_data="hello words"
file_path="C:/Users/vikra/OneDrive/Desktop/text.txt"

with open(file_path,"w") as file:
    writer= csv.writer(file)
    for row3 in rows:
        writer.writerow(row3)
        print('file created ')