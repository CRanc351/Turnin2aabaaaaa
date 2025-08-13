# Author: Cullen Rance
# GitHub username: CRanc351
# Date: 08-12-2025
# Description: Sums the given numbers from a text file and rewrites it into another txt file.
# file_sum.py
def file_sum(file_name):
    """
    Sums the numbers in a text file and writes the result to 'sum.txt'.

    Arguement:
        file_name, some string that has a list of numbers inside of it.
    """
    #Intializes a variable to keep track of the running total. To sum the numbers in the list, we title this variable
    #total. We used a float instead of integer so we can sum floats if we are given them alongside integers from file.
    total = 0.0
    #Try block then used nested with statement to open given file read it and assign that read only view to
    # a new file called infile. For each line in the infile add them together toward the total which we define as a float value.
    # The for loop goes through every single line in the file until the entire given list is
    # processed and summed.
    # We then use strip to remove the white space between the lines.
    # The with statement opens and closes the file, so now we don't have to make a separate command to close it.
    try:
        with open(file_name, 'r') as infile:
            for line in infile:
                total += float(line.strip())
#We then use with statement command again to open and close the outfile, only this time we're writing to the sum.txt file
        # and posting the sum that we originally calculated from the previous step. Sum.txt file is a new file that
        # we've created with this step.
        # Outfile.write writes the string to a file, in this case the total variable that we defined earlier.
        # But we have to convert it to a string before that. And we're done.
        with open('sum.txt', 'w') as outfile:
            outfile.write(str(total))
