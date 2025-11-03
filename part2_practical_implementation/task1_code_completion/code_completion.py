from operator import itemgetter
import timeit

# Data to be sorted
users = [
    {'name': 'Alice', 'age': 30, 'role': 'developer'},
    {'name': 'Bob', 'age': 25, 'role': 'designer'},
    {'name': 'Charlie', 'age': 35, 'role': 'manager'}
]

# 1. Manual Implementation using a lambda function
def sort_dict_list_manual(dict_list, key):
  """Sorts a list of dictionaries by a specified key."""
  return sorted(dict_list, key=lambda x: x[key])

# 2. AI-Suggested Implementation using itemgetter
def sort_dict_list_ai(dict_list, key):
  """Sorts a list of dictionaries by a specified key using itemgetter."""
  return sorted(dict_list, key=itemgetter(key))

# --- Demonstration ---
print("--- Manual Implementation (Sorted by Age) ---")
sorted_by_age = sort_dict_list_manual(users, 'age')
print(sorted_by_age)
print("\n")

print("--- AI-Suggested Implementation (Sorted by Name) ---")
sorted_by_name = sort_dict_list_ai(users, 'name')
print(sorted_by_name)
print("\n")

# --- Performance Comparison (for demonstration on a larger scale) ---
# Note: For small lists, the difference is negligible.
# This code block shows how one might test performance on a larger dataset.
large_users_list = [{'name': f'user{i}', 'age': i} for i in range(10000, 0, -1)]

manual_time = timeit.timeit(lambda: sort_dict_list_manual(large_users_list, 'age'), number=100)
ai_time = timeit.timeit(lambda: sort_dict_list_ai(large_users_list, 'age'), number=100)

print("--- Performance on 10,000 items (100 runs) ---")
print(f"Manual (lambda) version took: {manual_time:.6f} seconds")
print(f"AI (itemgetter) version took: {ai_time:.6f} seconds")
if ai_time < manual_time:
    print("AI-suggested version was faster.")
else:
    print("Manual version was faster or equal.")