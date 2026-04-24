import pandas as pd
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.documents import Document

def build_vector_db():
    # 1. Load your existing project data
    logistics = pd.read_csv('logistics_data.csv')
    
    # 2. Convert Data Rows into "Documents" for the AI to read
    documents = []
    for _, row in logistics.iterrows():
        content = f"Order {row['order_id']} in {row['region']} has a shipping cost of ${row['shipping_cost']}. Profit is ${row['profit']}."
        documents.append(Document(page_content=content, metadata={"source": "logistics"}))

    # 3. Initialize Embeddings (Turning text into math)
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    # 4. Create the Vector Database (Saved locally in /db folder)
    vector_db = Chroma.from_documents(
        documents=documents, 
        embedding=embeddings, 
        persist_directory="./chroma_db"
    )
    return vector_db

if __name__ == "__main__":
    print("🚀 Building Vector Database...")
    build_vector_db()
    print("✅ Database ready at ./chroma_db")