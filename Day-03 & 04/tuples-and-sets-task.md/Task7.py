# 7. Function returning a frozenset from a list
def to_frozenset(items):
    return frozenset(items)

# A frozenset is immutable and hashable, which is required for any object to be used as a dictionary key.
sample_list = ["python", "sql", "git", "python"]
frozen_result = to_frozenset(sample_list)
print("7. Frozenset result:", frozen_result)