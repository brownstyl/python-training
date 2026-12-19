
def has_duplicate_reference(reference_ids):
    seen = ()
    for ids in reference_ids:

        if ids in seen:
            return True
        else:
            seen.append(ids)

    return False

print(has_duplicate_reference(["a1", "b2", "c3"]))  # False
print(has_duplicate_reference(["a1", "b2", "a1"]))  # True
print(has_duplicate_reference([]))
    