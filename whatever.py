student_data = {"id1": {"name": "John Doe", "age": 20, "grade": "A"},
                "id2": {"name": "Jane Smith", "age": 22, "grade": "B"},
                "id3": {"name": "Emily Davis", "age": 19, "grade": "A"},
                "id4": {"name": "Michael Brown", "age": 21, "grade": "C"}}
results = {}
seen_keys = []

for student_id, details in student_data.items():
    unique_key = (details['name'], details['age'], details['grade'])

    if unique_key not in seen_keys:
        seen_keys.append(unique_key)
        results[student_id] = details

        for k, v in results.items():
            print(k,":", v)
