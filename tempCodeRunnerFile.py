#Student Gradebook System
#Description: Manage a list of students and their grades for different subjects. 
#Calculate averages, find top performers, and save/load the data from a file.
#Topics Covered: Lists, Dictionaries (student: list_of_grades),
#Searching/Sorting (to rank students), File Processing (saving/loading data), Functions.
import csv  # Used for File Processing (saving/loading data)

# Define a constant for our filename
FILENAME = "gradebook.csv"

def load_data(filename):
    """
    Loads the gradebook data from a CSV file.
    Rebuilds the nested dictionary from the flat CSV rows.
    """
    gradebook = {}
    try:
        with open(filename, 'r', newline='') as f:
            reader = csv.reader(f)
            
            try:
                # Read and check the header row
                header = next(reader)
                if header != ["Student", "Subject", "Grade"]:
                    print(f"Warning: File has an unexpected format. Using default header.")
            except StopIteration:
                # File is empty
                return {}

            # Read the rest of the rows
            for row in reader:
                # Ensure row has the correct number of columns
                if len(row) == 3:
                    name, subject, grade_str = row
                    try:
                        grade = float(grade_str)
                        # If the student isn't in the dict, add them
                        if name not in gradebook:
                            gradebook[name] = {}
                        # Add the subject and grade
                        gradebook[name][subject] = grade
                    except ValueError:
                        print(f"Skipping invalid data in file: {row}")
                        
    except FileNotFoundError:
        # If the file isn't found, return a new, empty dictionary
        return {}
    
    return gradebook
import csv  # Used for File Processing (saving/loading data)

# Define a constant for our filename
FILENAME = "gradebook.csv"

def load_data(filename):
    """
    Loads the gradebook data from a CSV file.
    Rebuilds the nested dictionary from the flat CSV rows.
    """
    gradebook = {}
    try:
        with open(filename, 'r', newline='') as f:
            reader = csv.reader(f)
            
            try:
                # Read and check the header row
                header = next(reader)
                if header != ["Student", "Subject", "Grade"]:
                    print(f"Warning: File has an unexpected format. Using default header.")
            except StopIteration:
                # File is empty
                return {}

            # Read the rest of the rows
            for row in reader:
                # Ensure row has the correct number of columns
                if len(row) == 3:
                    name, subject, grade_str = row
                    try:
                        grade = float(grade_str)
                        # If the student isn't in the dict, add them
                        if name not in gradebook:
                            gradebook[name] = {}
                        # Add the subject and grade
                        gradebook[name][subject] = grade
                    except ValueError:
                        print(f"Skipping invalid data in file: {row}")
                        
    except FileNotFoundError:
        # If the file isn't found, return a new, empty dictionary
        return {}
    
    return gradebook

def save_data(gradebook, filename):
    """
    Saves the gradebook dictionary to a CSV file.
    Converts the nested dictionary into flat rows.
    """
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        
        # 1. Write the header row
        writer.writerow(["Student", "Subject", "Grade"])
        
        # 2. Iterate through the nested dictionary to write the data rows
        for name, subjects in gradebook.items():
            for subject, grade in subjects.items():
                writer.writerow([name, subject, grade])

# --- All other functions remain unchanged ---

def add_student(gradebook, name):
    """
    Adds a new student to the gradebook.
    """
    if name not in gradebook:
        gradebook[name] = {}
        print(f"Student '{name}' added.")
    else:
        print(f"Student '{name}' already exists.")

def add_grade(gradebook, name, subject, grade):
    """
    Adds or updates a grade for a specific student and subject.
    """
    if name in gradebook:
        try:
            grade_float = float(grade)
            gradebook[name][subject] = grade_float
            print(f"Grade {grade_float} added for {name} in {subject}.")
        except ValueError:
            print("Error: Grade must be a number.")
    else:
        print(f"Error: Student '{name}' not found. Please add the student first.")

def calculate_student_average(gradebook, name):
    """
    Calculates the average grade for a single student.
    """
    if name in gradebook:
        student_grades = gradebook[name]
        if not student_grades:
            return 0.0
        grades_list = list(student_grades.values())
        average = sum(grades_list) / len(grades_list)
        return average
    else:
        print(f"Error: Student '{name}' not found.")
        return 0.0

def rank_students(gradebook):
    """
    Calculates the average for all students and returns a sorted list.
    """
    student_averages = []
    for name in gradebook:
        average = calculate_student_average(gradebook, name)
        student_averages.append((average, name))
        
    student_averages.sort(reverse=True)
    return student_averages

def display_report(gradebook):
    """
    Prints a full report for all students and their grades.
    """
    print("\n--- 📚 Student Gradebook Report ---")
    if not gradebook:
        print("Gradebook is empty.")
        return

    for name, subjects in gradebook.items():
        print(f"\n**Student:** {name}")
        if not subjects:
            print("  No grades entered.")
        else:
            for subject, grade in subjects.items():
                print(f"  - {subject}: {grade}")
        
        average = calculate_student_average(gradebook, name)
        print(f"  **Average:** {average:.2f}")

# --- Main execution of the program ---
def main():
    # 1. Load data from file at the start
    gradebook = load_data(FILENAME)
    print(f"Loaded gradebook from '{FILENAME}'.")

    # 2. Add some data
    add_student(gradebook, "Alice")
    add_grade(gradebook, "Alice", "Math", 90)
    add_grade(gradebook, "Alice", "History", 85)

    add_student(gradebook, "Bob")
    add_grade(gradebook, "Bob", "Math", 92)
    add_grade(gradebook, "Bob", "Science", 88)

    add_student(gradebook, "Charlie")
    add_grade(gradebook, "Charlie", "Math", 78)
    add_grade(gradebook, "Charlie", "History", 95)
    add_grade(gradebook, "Charlie", "Science", 81)

    # 3. Display the current report
    display_report(gradebook)

    # 4. Show Searching/Sorting results
    print("\n--- 🏆 Student Rankings (Highest to Lowest) ---")
    ranked_list = rank_students(gradebook)
    
    for i, (average, name) in enumerate(ranked_list, 1):
        print(f"  {i}. {name}: {average:.2f}")

    if ranked_list:
        top_performer = ranked_list[0]
        print(f"\nTop Performer: {top_performer[1]} with an average of {top_performer[0]:.2f}")

    # 5. Save all changes back to the file
    save_data(gradebook, FILENAME)
    print(f"\nAll changes saved to '{FILENAME}'.")

if __name__ == "__main__":
    main()