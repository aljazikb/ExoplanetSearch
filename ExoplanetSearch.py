** start of main.py **

def has_exoplanet(readings):
    # Step 1: convert each character to a numerical value
    values = []
    for ch in readings:
        if '0' <= ch <= '9':
            values.append(int(ch))
        else:  # 'A'-'Z'
            values.append(ord(ch) - ord('A') + 10)

    # Step 2: calculate average
    total = 0
    for val in values:
        total += val
    average = total / len(values)

    # Step 3: check for transit (reading ≤ 80% of average)
    threshold = 0.8 * average
    for val in values:
        if val <= threshold:
            return True  # exoplanet detected

    return False  # no exoplanet detected


** end of main.py **

