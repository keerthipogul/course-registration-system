# algorithms.py

# -------- MERGE SORT (used for sorting courses by credits) --------
def merge_sort(courses):
    if len(courses) <= 1:
        return courses

    mid = len(courses) // 2
    left = merge_sort(courses[:mid])
    right = merge_sort(courses[mid:])

    return merge(left, right)

def merge(left, right):
    sorted_list = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i]['credits'] < right[j]['credits']:
            sorted_list.append(left[i])
            i += 1
        else:
            sorted_list.append(right[j])
            j += 1

    sorted_list.extend(left[i:])
    sorted_list.extend(right[j:])
    return sorted_list


# -------- GREEDY SCHEDULING ALGORITHM (for timetable) --------
def generate_timetable(courses):
    """
    courses: list of dicts like [{'name': 'DBMS', 'credits': 3}, ...]
    """
    timetable = {}
    time_slots = ["9:00 AM", "10:00 AM", "11:00 AM", "1:00 PM", "2:00 PM", "3:00 PM"]

    # Sort by credits first (lower credit → earlier slot)
    sorted_courses = merge_sort(courses)

    for i, course in enumerate(sorted_courses):
        timetable[course['name']] = time_slots[i % len(time_slots)]

    return timetable
