def count_in_list(lst: list, item: any) -> int:
    """Count how many times item appears in lst."""
    return sum(1 for element in lst if element == item)
