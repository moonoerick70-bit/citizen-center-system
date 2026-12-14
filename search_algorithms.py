def linear_search(records, target):
    target = str(target).lower()
    for record in records:
        if record.client_id.lower() == target or record.full_name.lower() == target:
            return record
    return None

def binary_search(records, target):
    """Records must already be sorted by Client ID (string comparison)."""
    target = str(target).lower()
    low, high = 0, len(records) - 1
    while low <= high:
        mid = (low + high) // 2
        value = records[mid].client_id.lower()
        if value == target:
            return records[mid]
        if value < target:
            low = mid + 1
        else:
            high = mid - 1
    return None
