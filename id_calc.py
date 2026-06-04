def sum_of_odds_from_id(student_id):

    cleaned = student_id.replace(" ", "")

    if cleaned == "" or not cleaned.isdigit():
        return 0

    digit_sum = sum(int(i) for i in cleaned)

    return sum(i for i in range(1, digit_sum+1) if i % 2 == 1)