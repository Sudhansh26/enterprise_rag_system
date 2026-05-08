ALLOWED_TOPICS = [

    "finance",
    "stock",
    "market",
    "revenue",
    "profit",

    "hr",
    "employee",
    "leave",
    "remote",
    "salary",

    "engineering",
    "vector",
    "retrieval",
    "fastapi",
    "docker",
    "metadata",
    "security",
    "ai"
]


def is_allowed_query(query):

    query = query.lower()

    for topic in ALLOWED_TOPICS:

        if topic in query:

            return True

    return False