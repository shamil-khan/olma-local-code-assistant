# Local AI Code Assistant for React, TypeScript, TailwindCSS, Zustand, Axios

This repository sets up a local AI assistant you can use while developing web applications. It uses Tülu (an instruction-tuned LLM) and can reference your own PDF/Epub books for context using Retrieval-Augmented Generation (RAG).

## Requirements

- Linux (tested on Ubuntu/Zorin)
- Python 3.10+
- Ollama: https://ollama.com/download
- Place your books in the `books/` directory

## Setup

1. Clone or copy this repo:
   ```bash
   git clone https://github.com/yourusername/olma-local-code-assistant.git
   cd olma-local-code-assistant

2. Install requirements:
   ```bash 
   pip install -r requirements.txt

3. Start Ollama and download the model:
   ```bash 
   ollama serve
   ollama pull allenai/tulu-7b-q4_K_M

4. Create the books directory and put your PDF/Epub files there.

5. Extract text from your books:
   ```bash 
   chmod +x extract_pdfs.sh
   chmod +x extract_epubs.sh
   ./extract_pdfs.sh
   ./extract_epubs.sh

6. Build the book index:
   ```bash 
   python3 build_index.py

7. Start the AI assistant API:
   ```bash 
   uvicorn main:app --reload --host 0.0.0.0 --port 8000

8. (Optional) Integrate with VSCode using the OpenAI or CodeGPT extension and point it to http://localhost:8000/assistant


## 🛠️ **How to Use This in VSCode**

1. **Open the folder in VSCode:**
   ```bash
   code .

2. **Open a terminal in VSCode and run the setup steps above.**

3. **Install the Ollama extension** (if you want to chat directly with the model) or configure the OpenAI extension to use your local API endpoint.**

4. **Ask questions** via the extension or by visiting http://localhost:8000/assistant?question=... in your browser.**

5. **To add codebase retrieval:**

Copy build_index.py, modify it to index your project folder, and use both book and code context in your prompt.

## **Integration with VSCode**
* Install the OpenAI extension or CodeGPT.
* Set the API endpoint to http://localhost:8000/assistant.
* Start chatting with your local assistant!

## 🧩 **Next Steps**
* Add your books to the books/ directory.
* Run the extraction and indexing scripts.
* Start the API and connect to it from VSCode.
* Optionally, enhance the assistant to also index your codebase for even more personalized answers.

## **How it Works**
* Uses Tülu via Ollama for code Q&A.
* Retrieves relevant context from your books using LlamaIndex and RAG.
* You can extend it to index your codebase as well.

**Happy coding!** 🚀

