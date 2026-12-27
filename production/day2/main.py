
def has_duplicate_reference(reference_ids):
    seen = set()
    for ids in reference_ids:

        if ids in seen:
            return True
        else:
            seen.add(ids)

    return False

print(has_duplicate_reference(["a1", "b2", "c3"]))  # False
print({"a1", "b2"})  # True
print(has_duplicate_reference([]))
    