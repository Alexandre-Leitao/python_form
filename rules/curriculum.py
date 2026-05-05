
def rules_name_of_project(name):
    if not name:
        return False

    if len(name) > 50:
        return False

    return True