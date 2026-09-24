"""
Custom Python Tools for Student Utility Agent
"""

def calculate_percentage(marks_obtained: float, total_marks: float) -> str:
    """Calculates the percentage scored from marks obtained and total marks.

    Args:
        marks_obtained: Marks obtained by the student.
        total_marks: Total maximum marks.

    Returns:
        Formatted percentage score string.
    """
    if total_marks <= 0:
        return "Error: Total marks must be greater than zero."
    percentage = (marks_obtained / total_marks) * 100
    return f"Scored {marks_obtained} out of {total_marks}. Percentage = {percentage:.2f}%"


def calculate_attendance(attended_classes: int, total_classes: int) -> str:
    """Calculates attendance percentage and checks 75% exam eligibility requirement.

    Args:
        attended_classes: Number of classes attended by student.
        total_classes: Total number of classes held.

    Returns:
        Attendance percentage and eligibility status.
    """
    if total_classes <= 0:
        return "Error: Total classes must be greater than zero."
    attendance_pct = (attended_classes / total_classes) * 100
    status = "Eligible for examinations" if attendance_pct >= 75 else "NOT eligible (Requires min 75% attendance)"
    return f"Attended {attended_classes}/{total_classes} classes. Attendance = {attendance_pct:.2f}%. Status: {status}."


def calculate_grade(percentage: float) -> str:
    """Calculates letter grade based on percentage.

    Args:
        percentage: Student percentage (0-100).

    Returns:
        Grade assignment.
    """
    if percentage >= 90:
        grade = "A+ (Outstanding)"
    elif percentage >= 80:
        grade = "A (Excellent)"
    elif percentage >= 70:
        grade = "B (Good)"
    elif percentage >= 60:
        grade = "C (Satisfactory)"
    elif percentage >= 50:
        grade = "D (Pass)"
    else:
        grade = "F (Fail)"
    return f"Percentage: {percentage:.2f}% -> Calculated Grade: {grade}"


def calculate_simple_interest(principal: float, rate: float, time_years: float) -> str:
    """Calculates simple interest for student loans or savings.

    Args:
        principal: Principal amount.
        rate: Annual interest rate in percentage.
        time_years: Time duration in years.

    Returns:
        Calculated simple interest and total amount.
    """
    interest = (principal * rate * time_years) / 100
    total_amount = principal + interest
    return f"Principal: {principal}, Rate: {rate}%, Time: {time_years} years -> Simple Interest = {interest:.2f}, Total Payable = {total_amount:.2f}"
