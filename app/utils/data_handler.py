import os
import json

DOCUMENT_PATH = "data/documents.json"
USER_PATH = "data/users.json"


def load_users():
    if not os.path.exists(USER_PATH):
        return []
    
    with open(USER_PATH, "r") as file:
        return json.load(file)


def load_documents():
    if not os.path.exists(DOCUMENT_PATH):
        return []
    
    with open(DOCUMENT_PATH, "r") as file:
        return json.load(file)


def save_documents(documents):
    with open(DOCUMENT_PATH, "w") as file:
        json.dump(documents, file, indent=4)


def get_user_by_id(user_id):
    users = load_users()

    for user in users:
        if user["id"] == user_id:
            return user
        
    return None


def get_document_by_id(document_id):
    documents = load_documents()
    
    try:
        document_id_int = int(document_id)
    except ValueError:
        return None
    
    for document in documents:
        if document["id"] == document_id_int:
            return document
        
    return None