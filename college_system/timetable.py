# timetable.py
# --------------------------
# DAA concept: Graph Coloring
# Used for timetable scheduling to avoid course clashes

# Example course conflict graph (edges mean conflict)
graph = {
    'Math': ['Physics', 'Chemistry'],
    'Physics': ['Math', 'Biology'],
    'Chemistry': ['Math'],
    'Biology': ['Physics', 'Computer Science'],
    'Computer Science': ['Biology']
}

# available time slots
time_slots = ['Mon 9AM', 'Mon 11AM', 'Tue 9AM', 'Tue 11AM']

def assign_times(graph, slots):
    result = {}  # stores assigned slot for each course

    for course in graph:
        used = [result[adj] for adj in graph[course] if adj in result]
        for slot in slots:
            if slot not in used:
                result[course] = slot
                break

    return result


if __name__ == "__main__":
    schedule = assign_times(graph, time_slots)
    print("📅 Generated Timetable:")
    for course, time in schedule.items():
        print(f"{course:20s} → {time}")
