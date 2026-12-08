###
# Prints employees employed in a specified position.
file_name = 'it_company.csv'
job_title = 'Software Engineer'

ile = 0

with open(file_name) as file:
    for line in file:
        if job_title in line:
            ile += 1

print(ile)