import platform    # For obtaining the operating system information
import os          # Import the os module to clear screen

''' Defined function for a clearing screen  '''
''' Works with Windows and MacOS or Linux   '''
def clr_scr():
    #Python program to clear screen
    #Get command to execute
    if(platform.system().lower()=="windows"):
        cmd='cls'
    else:
        cmd='clear'   
    # Run command
    os.system(cmd)
'''+++++++++++++++++++++++++++++++++++++'''


''' Defined function for a linear search  '''
''' inList is a list of values and key    '''
''' contains the value being searched for '''
''' returns the index of value or returns '''
''' -1 to indicate value is NOT found     '''

def linear_search(inList, key):
    for index in range(len(inList)):
        if inList[index] == key:
            return index
    return -1   # value not found in list

'''+++++++++++++++++++++++++++++++++++++'''

''' Defined function for a outputting search return  '''
def print_search_results (lname, mt1, mt2, final, found_key):
    avg_score = (mt1[found_key] + mt2[found_key] + final[found_key])/3
    lg = compute_letter_grade(avg_score)
    print(f"Student grade : {lname[found_key]}, {avg_score:.1f}, {lg}")

'''+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++'''

''' Defined function for computing letter      '''
''' grade with an input average value.         '''
''' Returns a character that is a letter grade '''
def compute_letter_grade (average):
    if average >= 90:
        grade = "A"
    elif average >= 80:
        grade = "B"
    elif average >= 70:
        grade = "C"
    elif average >= 60:
        grade = "D"
    else:
        grade = "F"
    return grade
'''+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++'''

scores_file_name = "StudentInfo.tsv";
# report_file_name = "report.txt"

# Initialize arrays / lists for score data
first_names = []
last_names = []
midterm1_scores = []
midterm2_scores = []
final_scores = []

# Get the name of the student information file
# scores_file = input("Enter the scores file name: ")

# Read the scores
with open(scores_file_name) as file:
    lines = file.readlines()
    
#print(lines) # test print the output of lines

# Distribute values from each string line into separate lists
for line in lines:
    #print(line)
    fields = line.split() # if no separator argument given; white spaces are separators
    #print (fields)

    last_names.append(fields[0])
    first_names.append(fields[1])
    midterm1_scores.append(int(fields[2]))
    midterm2_scores.append(int(fields[3]))
    final_scores.append(int(fields[4]))

file.close()


''' This code has user input a search for last name '''
# clr_scr()
keepGoing = "Y"
while keepGoing == "Y":
    print("Student names")
    print("-------------")
    for i in range(len(last_names)):
        print(last_names[i])
    key = input('Enter a student\'s last name to search for: ')

    key_index = linear_search(last_names, key)

    if key_index == -1:
        print(str(key) + ' was not found.')
    else:
        print_search_results(last_names, midterm1_scores, midterm2_scores, final_scores, key_index)
    keepGoing = input("Continue? (Y)").upper()
    if keepGoing == "Y":
        clr_scr()
    else:
        print("Program complete; keeping smiling!")
        
'''+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++'''

''' This code is not used for this modified assignment '''
''' **************************************************
# Open the report file for writing
with open(report_file_name, "+w") as output_file:

    # Output the data and later grade for each student
    for n in range(len(first_names)):

        # Compute the letter grade
        average = (midterm1_scores[n]
                   + midterm2_scores[n]
                   + final_scores[n]) / 3
        grade = compute_letter_grade(average)

        # Output the data and letter grade for each student
        print("{}\t{}\t{}\t{}\t{}\t{}".format(
            last_names[n],
            first_names[n],
            midterm1_scores[n],
            midterm2_scores[n],
            final_scores[n],
            grade),
              file=output_file)

    # Write averages to file
    print("\nAverages: midterm1 {:.2f}, midterm2 {:.2f}, final {:.2f}"
          .format(sum(midterm1_scores) / len(midterm1_scores),
                  sum(midterm2_scores) / len(midterm2_scores),
                  sum(final_scores) / len(final_scores)),
          file=output_file)
          
#********************************************************'''
