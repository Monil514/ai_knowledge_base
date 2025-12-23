import os
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA
from langchain_groq import ChatGroq

class RAGAgent:
    def __init__(self, folder_path="documents", index_path="embeddings/faiss_index"):
        self.folder_path = folder_path
        self.index_path = index_path
        
        # Initialize Embeddings
        self.embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        
        # Logic to Load or Create Index
        if os.path.exists(self.index_path):
            print("✅ Loading existing FAISS index...")
            # allow_dangerous_deserialization is required for loading local FAISS files
            self.vector_db = FAISS.load_local(
                self.index_path, 
                self.embeddings, 
                allow_dangerous_deserialization=True
            )
        else:
            print("⚙️ FAISS index not found. Building from PDFs...")
            self.vector_db = self._build_index()
            # Save the index to disk
            os.makedirs(os.path.dirname(self.index_path), exist_ok=True)
            self.vector_db.save_local(self.index_path)

        # Initialize Groq LLM
        # Note: Ensure GROQ_API_KEY is in your environment variables
        self.llm = ChatGroq(
            model_name="llama-3.3-70b-versatile",
            temperature=0
        )
        
        # Set up Retrieval Chain
        self.qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=self.vector_db.as_retriever(search_kwargs={"k": 2})
        )

    def _build_index(self):
        if not os.path.exists(self.folder_path):
            os.makedirs(self.folder_path)
            raise FileNotFoundError(f"Created '{self.folder_path}' folder. Please add your PDF and run again.")

        docs = []
        for file in os.listdir(self.folder_path):
            if file.endswith(".pdf"):
                loader = PyPDFLoader(os.path.join(self.folder_path, file))
                docs.extend(loader.load())

        if not docs:
            raise ValueError(f"No PDF files found in {self.folder_path}. Please upload your policy PDF.")

        # Chunk the text for better search accuracy
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
        chunks = text_splitter.split_documents(docs)
        return FAISS.from_documents(chunks, self.embeddings)

    def ask(self, question: str):
        try:
            # We guide the LLM to only use the provided PDF data
            response = self.qa_chain.invoke({"query": question})
            return response["result"]
        except Exception as e:
            return f"Error processing policy question: {str(e)}"