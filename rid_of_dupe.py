dict = {
    'id1': {'name': ['Sukrit'], 'class': ['V'], 'subject_integration': ['Maths, Science, English']},
    'id2': {'name': ['Sriker'], 'class': ['V'], 'subject_integration': ['Maths, Science, English']},
    'id3': {'name': ['Ansh'], 'class': ['V'], 'subject_integration': ['Maths, Science, English']},
    'id4': {'name': ['Ankit'], 'class': ['V'], 'subject_integration': ['Maths, Science, English']},
}

result = {}

for key,value in dict.items():
    if value not in result.values():
        result[key] = value

print(result)

