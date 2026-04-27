import csv

file_path = 'data/country.csv'

with open(file_path, encoding='utf8') as f:
    csv_reader = csv.reader(f, delimiter=',')

    # next() function skips current line and goes to next
    #next(csv_reader)
    # Basic printing of all rows/records
    #for line in csv_reader:
       #print(line)


    # Access the index number /get access to the headers
    # for each row, get row number row line data
    #for line_no, line in enumerate(csv_reader, 1):
        # If line 1 print separate as headers
    #    if line_no == 1:
    #        print("Header:")
    #        print(line)
    #       print('Data:')
    #    else: # else just print the data line
    #        print(line)


# opening csv as a dictionary       
#with open(file_path, encoding='utf8') as f:
#   csv_reader = csv.DictReader(f)

#   next(csv_reader)

#   for dict in csv_reader:
        # print(f'The are of {dict['name']} is {dict['area']} km2')
        #print(dict)



# opening as dictionary but with customer field names
field_names = ['Country Name', 'Area', 'Code2', 'Code3']
with open(file_path, encoding='utf8') as f:
    csv_reader = csv.DictReader(f, field_names)

    for dict in csv_reader:
        print(dict)
