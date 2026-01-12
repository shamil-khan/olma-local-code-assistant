from llama_index import SimpleDirectoryReader, VectorStoreIndex, ServiceContext
from llama_index.llms.ollama import Ollama

# Use quantized Tülu model
llm = Ollama(model="allenai/tulu-7b-q4_K_M")
reader = SimpleDirectoryReader(path="books/book_texts")
index = VectorStoreIndex.from_documents(
    reader.load_data(),
    service_context=ServiceContext.from_defaults(llm=llm)
)
index.storage_context.persist(persist_dir="books/book_index", overwrite=True)
print("Book index built successfully.")