🧠 Sovereign HR Intelligence

AI-Powered HR Knowledge Base with RAG, LLM & MongoDB

Sovereign HR Intelligence is an enterprise-grade AI HR assistant that enables organizations to query company policies (PDFs) and employee HR data (MongoDB) using natural language, powered by Retrieval-Augmented Generation (RAG) and Large Language Models (LLMs).

🚀 Key Features

1) 🔍 Semantic search over documents using embeddings  
2) 📄 PDF ingestion and chunk-based retrieval  
3) 🧠 Hybrid RAG pipeline (Documents + Database)  
4) 🗄 MongoDB integration for structured HR queries  
5) 🤖 LLM-powered natural language responses  
6) ⚡ Modular agent-based architecture  
7) 🔐 Environment-based configuration (.env)  
8) 📦 Clean, production-ready project structure  

🧩 Tech Stack

Language        : Python 3.8+  
UI              : Streamlit  
Database        : MongoDB  
AI / LLM        : Groq / OpenAI  
RAG Framework   : LangChain  
Embeddings      : Sentence Transformers  
PDF Parsing     : PyPDF  
Version Control : Git & GitHub  

## 📁 Project Structure

```bash
ai_knowledge_base/
│
├── app.py                  # Streamlit UI
├── database/
│   └── setup_mongo.py      # MongoDB setup & seed
│
├── documents/
│   └── leave_policy.pdf    # HR policy documents
│
├── utils/
│   ├── rag_agent.py        # PDF RAG engine
│   ├── mongo_agent.py     # MongoDB query engine
│   ├── hybrid_agent.py    # Query orchestration
│   └── llm_client.py      # LLM integration
│
├── embeddings/             # Vector store (generated at runtime)
├── .env                    # Environment variables
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```



⚠️ Notes

1) Vector embeddings (.pkl / .faiss) are generated at runtime and are not committed to GitHub  
2) Virtual environments are excluded using .gitignore  
3) Follows industry best practices for ML & LLM projects  

🛠️ Setup Instructions

1️⃣ Clone Repository
git clone https://github.com/Monil514/ai_knowledge_base.git
cd ai_knowledge_base

2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate   # Windows

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Configure Environment Variables (.env)
LLM_API_KEY=your_api_key_here
MONGO_URI=your_mongodb_connection_string

5️⃣ Run Application
streamlit run app.py

💬 Example Queries

• How many leaves did employee E101 take last year?  
• What is our company leave policy?  

📈 Future Enhancements

1) 🔐 Role-based authentication (HR vs Employee)  
2) 🌐 Web UI (Streamlit / React)  
3) 🐳 Docker deployment  
4) 📊 Audit logs & monitoring  
5) ☁️ Cloud deployment (AWS / GCP)  












