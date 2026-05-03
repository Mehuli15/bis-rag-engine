🚀 BIS Standards Recommendation Engine
AI Assistant for Indian MSEs 🇮🇳

Smart retrieval + AI reranking system to help Micro & Small Enterprises quickly find relevant BIS (Bureau of Indian Standards) standards for their products.

📌 Problem Statement

Indian MSEs struggle to:

Identify relevant BIS standards for their products
Navigate large, unstructured documentation
Ensure compliance efficiently

This leads to delays, non-compliance, and reduced competitiveness.

💡 Solution

We built a RAG-based (Retrieval-Augmented Generation) recommendation engine that:

🔍 Understands product queries (e.g., cement, LED lighting)
📚 Retrieves relevant BIS standard chunks using semantic search
🧠 Re-ranks results using an AI cross-encoder
⚡ Returns top recommendations with reasoning
🏗️ System Architecture
User Query
    ↓
Sentence Transformer (Embedding)
    ↓
FAISS Vector Search (Top-K Retrieval)
    ↓
Cross-Encoder Reranker (Relevance Boost)
    ↓
Top-K Standards + Explanation
    ↓
Streamlit UI
🧠 Key Features
✅ Semantic search using SentenceTransformers
✅ Fast vector retrieval using FAISS
✅ AI reranking using Cross-Encoder
✅ Clean dark-mode UI (Streamlit)
✅ Explainable recommendations
✅ Evaluation using Hit@3, MRR@5, Latency
📊 Evaluation Metrics
Metric	Purpose
Hit Rate @3	At least 1 correct in top 3
MRR @5	Ranking quality of first hit
Latency	System response time
⚙️ Tech Stack
Python
Sentence Transformers
FAISS
Cross-Encoder (MS MARCO)
Streamlit
NumPy
📂 Project Structure
bis-rag-engine/
│── app.py
│── generate_results.py
│── eval_script.py
│── results.json
│
├── data/
│   ├── cleaned_chunks.json
│   ├── embeddings.npy
│   ├── faiss.index
│   ├── public_test_set.json
│
├── src/
│   └── retriever.py
▶️ How to Run
1️⃣ Install dependencies
pip install -r requirements.txt
2️⃣ Run the UI
streamlit run app.py

Open in browser:

http://localhost:8501
3️⃣ Generate Results (for evaluation)
python generate_results.py
4️⃣ Evaluate Performance
python eval_script.py --results results.json
🧪 Sample Query
cement
Output:
IS 269: Ordinary Portland Cement
IS 12269: 53 Grade Cement
IS 8112: 43 Grade Cement
📈 Performance (Sample)
Hit Rate @3: 80%+
MRR @5: 0.70+
Avg Latency: <1s
🌍 Impact on MSEs
⚡ Faster compliance discovery
📉 Reduced regulatory confusion
📊 Better product standardization
🚀 Improved market readiness
👩‍💻 Future Improvements
Multilingual query support
Sector-specific filtering
Real-time BIS updates
PDF/document upload for auto-matching
🙌 Acknowledgements
Bureau of Indian Standards (BIS)
SentenceTransformers & HuggingFace
FAISS by Meta
🏁 Final Note

This project demonstrates how AI + Retrieval Systems can simplify compliance and empower Indian MSEs at scale.