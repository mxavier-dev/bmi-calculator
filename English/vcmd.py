def only_numbers_height(char):
    """Validates if the string `char` is an acceptable number for the Entry.
    Rules:
    - allow empty string (so user can clear field)
    - allow only digits and at most one comma (for decimal separator)
    - do not allow starting with a comma
    - limit length to 3 characters (to prevent excessively long input)
    """
    if char == '':
        return True
    if char.count(',') > 1:
        return False
    if char[0] == ',':
        return False
    if len(char) > 3:
        return False
    if all(c in '0123456789,' for c in char):
        return True
    return False

def only_numbers_weight(char):
    """Validates if the string `char` is an acceptable number for the Entry.
    Rules:
    - allow empty string (so user can clear field)
    - allow only digits and at most one comma (for decimal separator)
    - do not allow starting with a comma
    - limit length to 5 characters (to prevent excessively long input)
    """
    if char == '':
        return True
    if char.count(',') > 1:
        return False
    if char[0] == ',':
        return False
    if len(char) > 5:
        return False
    if all(c in '0123456789,' for c in char):
        return True
    return False
