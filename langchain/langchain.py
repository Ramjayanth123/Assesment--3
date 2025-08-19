from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders.csv_loader import CSVLoader
from langchain_core.prompts import PromptTemplate
from langchain_core.vectorstores import ChromaDB
import streamlit

llm  = ChatGoogleGenerativeAI()
loader = CSVLoader(file_path="./programs_detailed_boostcamp_kaggle.csv")

data = loader.load()

text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=0)
texts = text_splitter.split_text(data)

vector_store = ChromaDB()
vector_store.add_documents()





