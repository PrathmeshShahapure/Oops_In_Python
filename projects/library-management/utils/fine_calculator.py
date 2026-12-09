from datetime import date,timedelta

def calculate_fine(due_date, return_date):
    days=(return_date-due_date).days
    if days > 0:
        return days * 5

    return 0
