def can_access(user, document, action):
    role = user["role"]

    # Admin: full access
    if role == "admin":
        return True

    # Department manager: full access within department
    if role == "department_manager":
        if user["department"] == document["department"]:
            return True

    # Editor: can read & write assigned docs
    if role == "editor":
        if user["id"] in document["editors"]:
            return True
        if action == "read" and user["id"] in document["viewers"]:
            return True

    # Viewer: read only
    if role == "viewer":
        if action == "read" and user["id"] in document["viewers"]:
            return True

    return False