ROLE_PERMISSIONS = {

    "finance": ["finance"],

    "hr": ["hr"],

    "engineering": ["engineering"],

    "executive": [
        "finance",
        "hr",
        "general"
    ]
}



def has_access(user_role, document_department):

    allowed_departments = ROLE_PERMISSIONS.get(
        user_role,
        []
    )

    return (
        document_department
        in allowed_departments
    )