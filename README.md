# SaralNepali

**SaralNepali** is a document-based question-answering assistant
designed to help users understand Nepali passport-related government
information in simple language. Users can ask questions in Nepali,
Romanized Nepali, or English. The system retrieves relevant passages
from its prepared document knowledge base and uses a large language
model to generate an answer with source document and page references.

> **Project status:** Academic / MVP prototype. It is not an official
> government service and its answers must be checked against current
> official documents.

------------------------------------------------------------------------

## Table of Contents

-   [Features](#features)
-   [Technology Stack](#technology-stack)
-   [How It Works](#how-it-works)
-   [Knowledge Base](#knowledge-base)
-   [What We Implemented](#what-we-implemented)
-   [Problems Faced and Solutions](#problems-faced-and-solutions)
-   [Limitations](#limitations)
-   [Project Structure](#project-structure)
-   [Requirements](#requirements)
-   [Setup and Installation](#setup-and-installation)
-   [Running the Application](#running-the-application)
-   [API Usage](#api-usage)
-   [Troubleshooting](#troubleshooting)
-   [Future Improvements](#future-improvements)

------------------------------------------------------------------------

## Features

-   Ask passport-related questions in Nepali, Romanized Nepali, and
    English.
-   Retrieve relevant passages from processed government documents.
-   Generate answers using the retrieved context.
-   Display source document IDs and page numbers with responses.
-   Render formatted responses, including headings, lists, bold text,
    and tables.
-   Provide a simple chat interface with suggested questions and a
    new-chat option.
-   Return an uncertainty response when the retrieved knowledge base
    does not contain enough information.

## Technology Stack

  Layer                    Technology
  ------------------------ ---------------------------------
  Frontend                 React, Vite
  UI icons                 lucide-react
  Markdown rendering       react-markdown, remark-gfm
  Backend API              Python, FastAPI
  API server               Uvicorn
  Embedding model          `intfloat/multilingual-e5-base`
  Vector search            FAISS
  Numerical processing     NumPy
  Language model API       Groq
  Current configured LLM   `openai/gpt-oss-120b`

## How It Works

SaralNepali follows a Retrieval-Augmented Generation (RAG) workflow.

1.  **Document collection:** Passport-related government documents are
    collected for the knowledge base.
2.  **Text extraction:** Text is extracted from the source documents.
    OCR is used where scanned pages require text recognition.
3.  **Text cleaning:** Extracted text is cleaned to remove unnecessary
    whitespace and improve readability while retaining page boundaries.
4.  **Chunking:** The cleaned text is divided into smaller passages.
    Chunk metadata retains document IDs and page numbers.
5.  **Embedding generation:** The `intfloat/multilingual-e5-base` model
    converts text chunks into 768-dimensional vector embeddings.
6.  **Vector indexing:** FAISS stores the embeddings and performs
    similarity search.
7.  **Question retrieval:** A user's question is converted into an
    embedding and compared with the indexed chunks.
8.  **Answer generation:** Retrieved passages are supplied to the
    Groq-hosted language model as context. The model is instructed to
    answer from the supplied context rather than inventing unsupported
    details.
9.  **Response display:** FastAPI returns the answer and source
    metadata. React displays the answer and its sources.

### RAG Workflow

``` text
Government Documents
        |
        v
Text Extraction / OCR
        |
        v
Text Cleaning
        |
        v
Text Chunking + Page Metadata
        |
        v
Multilingual Embeddings
        |
        v
FAISS Vector Index
        |
        v
      User Question
        |
        v
Question Embedding
        |
        v
FAISS Similarity Retrieval
        |
        v
Retrieved Context + User Question
        |
        v
Groq LLM
        |
        v
Answer + Source Metadata
        |
        v
React Chat Interface
```

## Knowledge Base

The current project knowledge base focuses on passport-related
information.

  -----------------------------------------------------------------------
  Document ID                         Document
  ----------------------------------- -----------------------------------
  `dop_kb_001`                        Department of Passports Citizen
                                      Charter

  `dop_kb_003`                        Passport Regulations, 2077,
                                      including the first amendment, 2078
  -----------------------------------------------------------------------

The FAQ document `dop_kb_002` was identified during development as
legacy MRP-related material. It should not be treated as current
guidance unless its contents are reviewed and clearly labelled as
historical or outdated.

The knowledge base is limited to the documents actually processed and
indexed in the project. It does not represent every government rule,
notice, or service.

## What We Implemented

### Document processing

-   Extracted text from passport-related PDF documents.
-   Used OCR for scanned document pages where required.
-   Cleaned extracted text and retained page-level separation.
-   Split cleaned content into chunks for retrieval.
-   Stored metadata such as document ID, page number, and chunk ID.

### Embedding and retrieval

-   Used `intfloat/multilingual-e5-base` for multilingual text
    embeddings.
-   Generated 768-dimensional embeddings.
-   Normalized embeddings before similarity search.
-   Used FAISS to search for the most similar chunks.
-   Applied a similarity threshold and a top-k retrieval limit.
-   Kept source metadata alongside the indexed chunks.

### Backend

-   Created a FastAPI application.
-   Implemented the `POST /api/chat` endpoint.
-   Connected the retrieval service to the Groq language model.
-   Returned generated answers together with source document IDs and
    page numbers.
-   Added CORS configuration for the local Vite development server.

### Frontend

-   Built a React chat interface.
-   Added suggested questions and a new-chat action.
-   Connected the frontend to the FastAPI endpoint.
-   Added a loading indicator and basic error handling.
-   Displayed source references with assistant responses.
-   Added Markdown rendering with `react-markdown` and `remark-gfm`.

## Problems Faced and Solutions

The following issues were encountered during development and addressed
sufficiently to continue building the MVP.

  ------------------------------------------------------------------------
  Problem                 Cause / Explanation     Resolution
  ----------------------- ----------------------- ------------------------
  Incorrect Python        Commands were sometimes Activated the backend
  environment             executed using the      virtual environment
                          global Python           before installing
                          installation instead of dependencies and running
                          the project's virtual   the server.
                          environment.            

  Missing Python packages Packages installed in   Installed and ran
                          one Python environment  backend dependencies in
                          were unavailable in     the same virtual
                          another.                environment.

  FAISS import error      The active Python       Corrected the Python
                          environment did not     environment and
                          have the required FAISS installed the required
                          package installed.      dependency there.

  Environment variable    The application         Placed the backend
  loading                 initially failed to     `.env` file in the
                          load the Groq API key   expected backend
                          because of              directory and loaded the
                          environment-file        key from it.
                          location or             
                          working-directory       
                          issues.                 

  LLM model availability  The initially selected  Changed the configured
                          Groq model returned a   model to
                          model-unavailable       `openai/gpt-oss-120b`.
                          error.                  

  FastAPI route           The chat endpoint       Registered the chat
  registration            initially returned a    router in the main
                          404 because the router  FastAPI application and
                          was not registered as   checked the OpenAPI
                          expected.               routes.

  Frontend Markdown       React does not          Added `react-markdown`
  displayed as plain text automatically interpret and `remark-gfm` to
                          Markdown strings as     render assistant
                          formatted content.      responses.

  Markdown component prop The installed           Moved the CSS class to a
  error                   `react-markdown`        normal wrapping `<div>`.
                          version rejected the    
                          `className` prop.       

  Retrieval returned      Similarity search can   Used chunk metadata, a
  weakly relevant         rank related but        top-k limit, and a
  passages                non-answering chunks    similarity threshold.
                          among the top results.  Retrieval precision
                                                  remains a limitation.

  OCR and document        Scanned pages and       Applied text-cleaning
  formatting noise        complex layouts can     and chunking steps,
                          produce imperfect       while retaining the
                          extracted text.         possibility of
                                                  extraction errors.
  ------------------------------------------------------------------------

## Limitations

SaralNepali is an academic MVP. The following limitations should be
considered when interpreting its responses.

1.  **Limited document coverage:** The knowledge base currently focuses
    on selected passport-related documents. It does not cover all
    Nepalese government services or every passport-related publication.

2.  **Retrieval accuracy:** FAISS similarity search may return passages
    that are related to a question but do not directly answer it.
    Relevant information may also be ranked lower than less useful
    passages.

3.  **OCR quality:** OCR errors in scanned documents can affect the
    quality of extracted text, embeddings, retrieval, and final answers.

4.  **Context fragmentation:** Chunking can separate related conditions
    or exceptions that appear in different parts of a document. The
    retriever may not always retrieve all the passages needed for a
    complete answer.

5.  **LLM hallucination risk:** The language model is instructed to use
    retrieved context, but it may still produce unsupported statements
    or misinterpret legal and procedural wording.

6.  **Source-reference limitations:** Displayed document IDs and page
    numbers identify retrieved passages. They do not independently prove
    that every statement in the generated answer is supported by those
    passages.

7.  **No live government integration:** The application does not connect
    to government databases and cannot verify a user's live passport
    application status.

8.  **No automatic document updates:** New rules, fees, notices, and
    procedural changes must be added to the knowledge base and
    reprocessed manually.

9.  **Not an official advisory service:** The system is an informational
    prototype. Users should verify important requirements and decisions
    against current official government publications or the relevant
    government office.

## Project Structure

The following is the logical structure of the project. Some
data-processing script filenames may differ depending on the final local
project files.

``` text
Saral_Nepali/
|
|-- backend/
|   |-- app/
|   |   |-- main.py
|   |   |-- routes/
|   |   |   |-- __init__.py
|   |   |   |-- chat.py
|   |   |
|   |   |-- services/
|   |       |-- retriever.py
|   |       |-- llm_services.py
|   |
|   |-- data/
|   |   |-- cleaned/
|   |   |-- chunked/
|   |   |-- vector_store/
|   |       |-- faiss.index
|   |       |-- metadata.json
|   |
|   |-- .env
|   |-- venv/
|
|-- frontend/
|   |-- src/
|   |   |-- services/
|   |   |   |-- chat.js
|   |   |
|   |   |-- App.jsx
|   |   |-- App.css
|   |
|   |-- package.json
|   |
|-- README.md
```

**Important:** The FAISS index and its metadata file must both exist
before starting the backend. The backend paths must match the actual
locations in your local project.

## Requirements

### Software

-   Python with a compatible version for the installed project
    dependencies.
-   Node.js and npm.
-   A Groq API key.
-   Internet access for Groq API requests and initial embedding-model
    download.

### Existing generated files

The backend expects the vector-store files to be available:

``` text
backend/data/vector_store/faiss.index
backend/data/vector_store/metadata.json
```

If these files are missing, run the project's document-processing,
chunking, embedding, and indexing scripts first. The exact script names
depend on the files in your repository.

## Setup and Installation

### 1. Clone or open the project

Open a terminal in the project root:

``` bash
cd Saral_Nepali
```

### 2. Set up the backend

Move into the backend directory:

``` bash
cd backend
```

Create a virtual environment if one does not already exist:

``` bash
python -m venv venv
```

Activate it on Windows PowerShell:

``` powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt:

``` cmd
venv\Scripts\activate.bat
```

Install the backend dependencies.

If a `requirements.txt` file exists:

``` bash
pip install -r requirements.txt
```

If no requirements file exists, install the packages used by the
backend:

``` bash
pip install fastapi uvicorn python-dotenv groq sentence-transformers faiss-cpu numpy
```

Do not install dependencies into the global Python environment when you
intend to run the application using this virtual environment.

### 3. Configure the Groq API key

Create a `.env` file inside the `backend` directory:

``` env
GROQ_API_KEY=your_groq_api_key_here
```

Replace the placeholder with your actual Groq API key.

Do not commit `.env` or expose your API key in source code, screenshots,
or public repositories.

### 4. Verify the vector store

Confirm that these files exist:

``` text
backend/data/vector_store/faiss.index
backend/data/vector_store/metadata.json
```

The index and metadata must come from the same embedding-generation run
and must have matching record order.

If they are missing, generate them using the document-processing scripts
developed for this project before starting the API.

### 5. Set up the frontend

Open a second terminal and move to the frontend directory:

``` bash
cd Saral_Nepali/frontend
```

Install frontend dependencies:

``` bash
npm install
```

Ensure the Markdown packages are installed:

``` bash
npm install react-markdown remark-gfm
```

## Running the Application

You need two terminals: one for the backend and one for the frontend.

### Terminal 1: Start the backend

From the `backend` directory, with the virtual environment activated:

``` bash
uvicorn app.main:app --reload
```

The API should be available at:

``` text
http://127.0.0.1:8000
```

Open the interactive API documentation:

``` text
http://127.0.0.1:8000/docs
```

The chat endpoint is:

``` text
POST http://127.0.0.1:8000/api/chat
```

### Terminal 2: Start the frontend

From the `frontend` directory:

``` bash
npm run dev
```

Vite will display the local frontend URL, normally:

``` text
http://localhost:5173
```

Open that URL in your browser.

### Application flow

1.  Open the SaralNepali frontend.
2.  Enter a question in Nepali, Romanized Nepali, or English.
3.  The frontend sends the question to the FastAPI backend.
4.  The backend retrieves relevant chunks from FAISS.
5.  The retrieved context is passed to the Groq language model.
6.  The generated answer and source metadata are returned to React.
7.  The frontend renders the answer and its source references.

## API Usage

### Endpoint

``` http
POST /api/chat
```

### Request body

``` json
{
    "question": "साधारण राहदानी बनाउन आवश्यक कागजात के के हुन्?"
}
```

### Example response structure

The actual answer and sources depend on the retrieved documents and
generated response.

``` json
{
    "answer": "Generated answer based on retrieved document context.",
    "sources": [
        {
            "document_id": "dop_kb_003",
            "page_number": 3
        }
    ]
}
```

## Troubleshooting

### `ModuleNotFoundError`

The backend is probably running with the wrong Python environment.

Activate the virtual environment and run:

``` powershell
.\venv\Scripts\Activate.ps1
uvicorn app.main:app --reload
```

### `faiss` import error

Install FAISS in the active virtual environment:

``` bash
pip install faiss-cpu
```

### Groq API error

Check that:

-   The `.env` file is inside the backend directory.
-   `GROQ_API_KEY` is correctly configured.
-   The API key is valid.
-   The configured model is available to your Groq account.

### Frontend cannot connect to backend

Check that:

-   FastAPI is running on port `8000`.
-   The frontend API URL points to `http://127.0.0.1:8000/api`.
-   The backend CORS configuration permits `http://localhost:5173`.

### Chat endpoint returns 404

Check that the chat router is included in `app/main.py`:

``` python
from app.routes.chat import router as chat_router

app.include_router(chat_router)
```

### Markdown is displayed as plain text

Confirm that the frontend imports:

``` jsx
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
```

And renders assistant messages using:

``` jsx
<div className="assistant-markdown">
    <ReactMarkdown remarkPlugins={[remarkGfm]}>
        {message.content}
    </ReactMarkdown>
</div>
```

## Future Improvements

-   Improve retrieval ranking and relevance filtering.
-   Add more verified and up-to-date government documents.
-   Improve OCR quality and layout-aware document extraction.
-   Improve chunking to preserve related rules, exceptions, and
    conditions.
-   Add stronger answer-grounding checks so generated claims can be
    traced to retrieved passages.
-   Add automated evaluation using a curated set of questions and
    expected source passages.
-   Add document versioning and a process for updating the knowledge
    base.
-   Integrate official services where authorized APIs are available.
-   Improve deployment, monitoring, and security for production use.

------------------------------------------------------------------------

## Disclaimer

SaralNepali is an academic prototype developed for demonstrating
document-based question answering using Retrieval-Augmented Generation.
It is not affiliated with or endorsed by the Government of Nepal or the
Department of Passports.

The generated responses may contain errors or incomplete information.
Always verify important passport requirements, fees, procedures, and
legal conditions using current official government sources.

------------------------------------------------------------------------

**SaralNepali - Nepali Government Document Assistant**
