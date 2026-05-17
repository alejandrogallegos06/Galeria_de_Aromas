# database.py
import firebase_admin
from firebase_admin import credentials, firestore
import os

# Path to the service account key (To be replaced by the user)
SERVICE_ACCOUNT_KEY = 'galeria-aromas-firebase-adminsdk.json'

def initialize_firebase():
    """Initializes the Firebase app."""
    if not firebase_admin._apps:
        # Check if the file exists before initializing
        if os.path.exists(SERVICE_ACCOUNT_KEY):
            cred = credentials.Certificate(SERVICE_ACCOUNT_KEY)
            firebase_admin.initialize_app(cred)
        else:
            print(f"Error: No se encontró el archivo de credenciales {SERVICE_ACCOUNT_KEY}")
            return None
    return firestore.client()

db = initialize_firebase()

def get_all(collection_name):
    """Retrieves all documents from a collection."""
    if not db: return []
    docs = db.collection(collection_name).stream()
    return [{**doc.to_dict(), 'id': doc.id} for doc in docs]

def add_document(collection_name, data):
    """Adds a new document to a collection."""
    if not db: return None
    _, doc_ref = db.collection(collection_name).add(data)
    return doc_ref.id

def update_document(collection_name, doc_id, data):
    """Updates an existing document."""
    if not db: return
    db.collection(collection_name).document(doc_id).update(data)

def delete_document(collection_name, doc_id):
    """Deletes a document."""
    if not db: return
    db.collection(collection_name).document(doc_id).delete()

def get_document(collection_name, doc_id):
    """Retrieves a single document."""
    if not db: return None
    doc = db.collection(collection_name).document(doc_id).get()
    if doc.exists:
        return {**doc.to_dict(), 'id': doc.id}
    return None

def seed_database(materials, perfumes):
    """Seeds the collections if they are empty."""
    if not db: return
    
    # Seed Raw Materials
    if not list(db.collection('raw_materials').limit(1).get()):
        print("Seeding raw materials...")
        for item in materials:
            db.collection('raw_materials').add(item)
            
    # Seed Perfumes
    if not list(db.collection('perfumes').limit(1).get()):
        print("Seeding perfumes...")
        for item in perfumes:
            db.collection('perfumes').add(item)
        print("Seeding complete.")
