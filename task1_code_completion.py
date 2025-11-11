def sort_dict_list(dict_list, key):
    """
    Sort a list of dictionaries by a specified key
    
    Args:
        dict_list (list): List of dictionaries to sort
        key (str): Dictionary key to sort by
    
    Returns:
        list: Sorted list of dictionaries
    """
    return sorted(dict_list, key=lambda x: x[key])

# Example usage:
if __name__ == "__main__":
    # Sample data
    people = [
        {"name": "John", "age": 30},
        {"name": "Alice", "age": 25},
        {"name": "Bob", "age": 35}
    ]
    
    # Sort by age
    sorted_by_age = sort_dict_list(people, "age")
    print("Sorted by age:", sorted_by_age)
    
    # Sort by name
    sorted_by_name = sort_dict_list(people, "name")
    print("Sorted by name:", sorted_by_name)