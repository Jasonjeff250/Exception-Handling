#A program to calculate the total marks for the student
def gmos():
    try:
        subjects=int(input("Enter the number of subjects:"))
        if subjects<=0:
            raise ValueError("Number of subject cannot be 0")
        return subjects
    except ValueError as e:
        print("Error:",e)
        return None
def get_marks(subject_number):
    try:
        mark=int(input(f"Enter score for subject {subject_number}:"))
    except ValueError as e:
        print("Scores should range between 0 and 100")
        return None
def calculate_average(total_marks,total_subjects):
    try:
        total_subjects=gmos()
        if total_subjects is None:
            return
        total_marks=0
        for i in range(1,total_subjects+1):
            marks=get_marks()
            if marks is None: 
                break
            total_marks+=marks
        average=total_marks/total_subjects
        return average
    except ZeroDivisionError:
        print("Error: Number of subjects cannot be zero.")
        return None
    except ArithmeticError:
        print("Mathematical operation is wrong")
        return None
    finally:
        print("Execution completed")
total_marks=458
total_subjects=8
#function call
if __name__=="__main__":
    average=calculate_average(total_marks,total_subjects)
    print("Average score",average)