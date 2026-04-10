def route_query(query):
    query = query.lower()

    if any(word in query for word in ["math", "calculate", "sum", "total","devide", "subtract", "multiply"]):
        return "math"
    elif any(word in query for word in ["legal", "law", "act", "section" ,"clause", "regulation","compliance","contract","court","case"]):
        return "legal"
    else:
        return "general"