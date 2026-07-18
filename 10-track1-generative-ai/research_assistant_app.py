
import gradio as gr
import sys
sys.path.insert(0, ".")

# In a real standalone app, the ResearchAssistant class and vector store setup
# would live in their own importable module - inlined here for a single-file demo.
from dotenv import load_dotenv
import os
from google import genai
from google.genai import types
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()
client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])

all_chunks = []
for pdf_path in ["data/product_manual.pdf", "data/warranty_policy.pdf"]:
    pages = PyPDFLoader(pdf_path).load()
    for page in pages:
        page.metadata["source_file"] = pdf_path.split("/")[-1]
    splitter = RecursiveCharacterTextSplitter(chunk_size=250, chunk_overlap=30)
    all_chunks.extend(splitter.split_documents(pages))

embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vector_store = FAISS.from_documents(all_chunks, embedding_model)
retriever = vector_store.as_retriever(search_kwargs={"k": 3})

def chat_fn(message, history):
    docs = retriever.invoke(message)
    context = "\n\n".join(f"[Source: {d.metadata['source_file']}] {d.page_content}" for d in docs)
    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents=f"Context:\n{context}\n\nQuestion: {message}",
        config=types.GenerateContentConfig(
            system_instruction="Answer using only the provided context, citing [Source: filename]. Say so if you do not know.",
            thinking_config=types.ThinkingConfig(thinking_budget=0),
        ),
    )
    return response.text

demo = gr.ChatInterface(
    fn=chat_fn,
    title="Document Research Assistant",
    description="Ask about the SmartHub product manual and warranty policy.",
)

if __name__ == "__main__":
    demo.launch()
