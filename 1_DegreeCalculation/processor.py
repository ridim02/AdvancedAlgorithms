from knapsack import get_best_up_to_100_credits


def get_classification(mark: float) -> str:
    if mark >= 70:
        return "First Class"
    if mark >= 60:
        return "Second Class (Upper Division) (2.1)"
    if mark >= 50:
        return "Second Class (Lower Division) (2.2)"
    if mark >= 40:
        return "Third Class"
    return "Fail"


def process_student_performance(student_data, modules_info):
    sid, marks = student_data["id"], student_data["marks"]

    # 1. Check if student has passed all attempted modules
    for code, mark in marks.items():
        if mark < 40:
            return {"Student ID": sid, "Classification": f"FAIL - Module {code} failed"}

    # 2. Separate levels & Exclude Pass/Fail (0-credit) modules
    l5_candidates, l6_items = [], []

    for code, mark in marks.items():
        if code in modules_info:
            credits, year = modules_info[code]
            if credits > 0:  # Exclude Pass/Fail
                if year == 2:
                    l5_candidates.append((credits, mark, code))
                elif year == 3:
                    l6_items.append((credits, mark, code))

    # Run knapsack to get total weighted marks, total credits used, and chosen modules
    l5_sum, l5_credits, l5_mods = get_best_up_to_100_credits(l5_candidates, 100)

    if l5_credits > 0:
        l5_avg = l5_sum / l5_credits
    else:
        l5_avg = 0

    # Level 6: All Modules --------

    l6_sum = 0
    l6_credits = 0

    for module in l6_items:
        credits = module[0]
        mark = module[1]

        l6_sum = l6_sum + (credits * mark)
        l6_credits = l6_credits + credits

    if l6_credits > 0:
        l6_avg = l6_sum / l6_credits
    else:
        l6_avg = 0

    # 5. Aggregate 3:1 Ratio
    final_mark = (l6_avg * 3 + l5_avg) / 4

    return {
        "Student ID": sid,
        "Level 5 Average": round(l5_avg, 2),
        "Level 6 Average": round(l6_avg, 2),
        "Final Aggregate": round(final_mark, 2),
        "Classification": get_classification(final_mark),
        "Level 5 Modules": ", ".join(l5_mods),
    }
