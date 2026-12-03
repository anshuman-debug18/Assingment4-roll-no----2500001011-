def total(marks):
    return sum(marks)

def average(marks):
    if not marks:
        raise ValueError("marks list cannot be empty")
    return sum(marks) / len(marks)
