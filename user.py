def document(doc) -> dict:
    return {
        "_id": str(doc["_id"]),
        "fname": doc["fname"],
        "lname": doc["lname"],
        "email": doc["email"],
        "sex": doc["sex"],
        "m_no": doc["m_no"],
        "date": doc["date"],
        "lev": doc["lev"],
        "id": doc["id"],
        "status": doc["status"],

       
    }

def collection(items) -> list:
    return [document(doc) for doc in items]