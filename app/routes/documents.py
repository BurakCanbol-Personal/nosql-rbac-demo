from flask import Blueprint, request, jsonify, abort

from app.utils.data_handler import get_document_by_id, get_user_by_id, load_documents, load_users, save_documents
from app.utils.roles import can_access

documents_bp = Blueprint("documents", __name__)

@documents_bp.route("/documents/<document_id>", methods=["GET"])
def get_document(document_id):
    
    user_id = request.headers.get("User-Id")
    if user_id is None:
        abort(400, description="User-Id header is required")
         
    user = get_user_by_id(user_id)
    if user is None:
        abort(404, description="User not found")
    
    document = get_document_by_id(document_id)
    if document is None:
        abort(404, description="Document not found")
    
    if not can_access(user, document, "read"):
        abort(403, description="Access denied")
    
    return jsonify(document)


@documents_bp.route("/documents/<document_id>", methods=["PUT"])
def update_document(document_id):
    
    user_id = request.headers.get("User-Id")
    if user_id is None:
        abort(400, description="User-Id header is required")
        
    user = get_user_by_id(user_id)
    if user is None:
        abort(404, description="User not found")
    
    document = get_document_by_id(document_id)
    if document is None:
        abort(404, description="Document not found")
    
    if not can_access(user, document, "write"):
        abort(403, description="Access denied")
        
    
    request_data = request.get_json()
    if request_data is None:
        abort(400, description="Request body must be valid JSON")
        
    new_content = request_data.get("content")
    if new_content is None or not new_content.strip():
        abort(400, description="Content is required")
        
    documents = load_documents()
    update_doc = None
    
    for doc in documents:
        if doc["id"] == document["id"]:
            doc["content"] = new_content.strip()
            update_doc = doc
            break
            
    save_documents(documents)
    
    if update_doc is None:
        abort(500, description="Failed to update document")
    
    return jsonify(update_doc)
    