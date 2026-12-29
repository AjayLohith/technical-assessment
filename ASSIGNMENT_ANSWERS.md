# Technical Assessment — Ajay Lohith Kulla

---

# Assignment 1 – Python and Database Programming

## 1. API Data Retrieval and Storage

**Implementation:** [`assignment1/books_fetcher.py`](file:///D:/Technical%20Assessment/assignment1/books_fetcher.py)

### Approach

For this task, I chose the [Open Library Search API](https://openlibrary.org/dev/docs/api/search), which returns book metadata in JSON format without requiring an API key. I used Python's `requests` library to fetch the data and built-in `sqlite3` to store it locally.

The script extracts each book's Open Library key (`key`), `title`, `author_name`, and `first_publish_year`, then stores them in a local SQLite table (`books`). Using the Open Library `key` as the `PRIMARY KEY` with `INSERT OR REPLACE` prevents duplicate entries when the script runs multiple times.

### Workflow

```mermaid
flowchart LR
    A["Open Library Search API"] --> B["fetch_books()"]
    B --> C["save_books() -> SQLite (books.db)"]
    C --> D["display_books() -> Console Output"]
```

### Explanation

- `fetch_books(query, limit)` requests JSON results from `https://openlibrary.org/search.json` with a 15-second timeout and checks HTTP status with `raise_for_status()`.
- `save_books(books, db_path)` creates the `books` table if it does not exist, joins `author_name` lists into a comma-separated string, handles missing authors or years as `None`, and uses parameterized SQL queries.
- `display_books(db_path)` queries `books.db` and prints each stored book cleanly.

---

## 2. Data Processing and Visualization

**Implementation:** [`assignment1/student_api.py`](file:///D:/Technical%20Assessment/assignment1/student_api.py) and [`assignment1/student_analysis.py`](file:///D:/Technical%20Assessment/assignment1/student_analysis.py)

### Approach

Because no external student scores API was provided, I built a small FastAPI service (`student_api.py`) serving a clearly labelled sample dataset (`SAMPLE_STUDENTS`), and a separate client script (`student_analysis.py`) that fetches the scores, calculates summary statistics, and saves a bar chart using `matplotlib`.

Keeping the API and analysis script separate decouples the data source from the visualization logic.

### Sample Dataset

| Student | Test Score |
| :--- | :--- |
| Rahul | 85 |
| Priya | 92 |
| Kiran | 76 |
| Sneha | 88 |
| Arjun | 69 |

### Observed Output

Running `student_analysis.py` against the local FastAPI server (`http://127.0.0.1:8000/students`) produced:

- **Total students:** 5
- **Average score:** `82.00 / 100`
- **Highest score:** `92` (Priya)
- **Lowest score:** `69` (Arjun)
- **Above average:** 3, **Below average:** 2
- **Saved chart:** [`assignment1/student_scores.png`](file:///D:/Technical%20Assessment/assignment1/student_scores.png)

![Student Test Score Analysis](assignment1/student_scores.png)

### Explanation

The bar chart displays each student's score with value labels above the bars and a dashed horizontal line at the class average (`82.00`), making it easy to see at a glance which students scored above or below average.

---

## 3. CSV Data Import to a Database

**Implementation:** [`assignment1/import_users.py`](file:///D:/Technical%20Assessment/assignment1/import_users.py) and [`assignment1/sample_users.csv`](file:///D:/Technical%20Assessment/assignment1/sample_users.csv)

### Approach

The script uses Python's built-in `csv` and `sqlite3` modules to read user records from `sample_users.csv` and store them in `users.db`. Email is enforced as `UNIQUE` because two users can share the same name.

### Sample CSV Data

```csv
name,email
Rahul,rahul@example.com
Priya,priya@example.com
Kiran,kiran@example.com
Sneha,sneha@example.com
```

### Observed Output

```text
Newly inserted rows: 4
Total users in database: 4
1. Rahul <rahul@example.com>
2. Priya <priya@example.com>
3. Kiran <kiran@example.com>
4. Sneha <sneha@example.com>
```

### Explanation

- `csv.DictReader` reads fields by column name rather than column index.
- Names and emails are stripped of extra whitespace, emails are lowercased for consistency, and rows with missing `name` or `email` are skipped.
- `INSERT OR IGNORE` combined with the `UNIQUE` constraint on `email` makes repeated imports idempotent.

---

## 4. Most Complex Python Code I Have Written

> **Verification required:** Personal authorship and experience claims below are carried over from the source draft (`D:\Technical Assessment - source draft.txt`) and local repository inspection (`D:\multi-source-rag-app`); please verify they reflect your own work before submitting.

**Project:** Multi-Source RAG System  
**Code:** [app/ingestion/pipeline.py](https://github.com/AjayLohith/multi-source-rag/blob/main/app/ingestion/pipeline.py)

One of the most challenging pieces of Python code I wrote is the async ingestion pipeline (`execute_ingestion_pipeline`) in my Multi-Source RAG project.

The main challenge was handling 9 different data formats (PDFs with per-page OCR fallback, CSV, SQL databases, DOCX, JSON, Markdown, plain text, web pages, and REST APIs) through one uniform flow. The pipeline resolves the right source adapter (`get_adapter_for_source`), extracts `RawDocument` records, normalizes them into `DocumentRecord` objects, checks for duplicate content using SHA-256 hashes, chunks the text, generates local `BGE-small-en-v1.5` embeddings, and upserts the vectors into Qdrant.

I also added stage-level tracking (`PipelineStage`), job status updates (`IngestionJob`), and Dead Letter Queue recording (`send_to_dead_letter`) so failures can be traced and retried without crashing the whole pipeline.

---

## 5. Most Complex Database Code I Have Written

> **Verification required:** Personal authorship and experience claims below are carried over from the source draft and local repository inspection (`D:\multi-source-rag-app`); please verify they reflect your own work before submitting.

**Project:** Multi-Source RAG System  
**Code:** [app/database/repository.py](https://github.com/AjayLohith/multi-source-rag/blob/main/app/database/repository.py) and [app/database/models.py](https://github.com/AjayLohith/multi-source-rag/blob/main/app/database/models.py)

In the same project, I built a SQLAlchemy database layer with five tables (`documents`, `ingestion_jobs`, `source_connections`, `failed_documents`, and `schema_versions`) and wrapped all queries inside a `Repository` class.

Keeping database access inside `Repository` separated SQLAlchemy session logic from the ingestion and API layers. It also supports content-hash lookups (`get_document_by_hash`) to skip re-embedding unchanged documents, job lifecycle tracking, and dual-runtime fallback between PostgreSQL and SQLite.

```mermaid
flowchart TD
    S["source_connections"] --> J["ingestion_jobs"]
    D["documents (content_hash indexed)"] --> J
    J --> F["failed_documents (DLQ)"]
    SV["schema_versions"]
```

---

# Assignment 2 – Artificial Intelligence and LLMs

## 1. Self-Assessment

**Rating scale:** `A` = can code independently | `B` = can code under supervision | `C` = have little or no understanding

> **Note for review:** The ratings below are carried over from the earlier draft (`D:\Technical Assessment - source draft.txt`). Please confirm they accurately reflect your own comfort level before submitting.

| Technology | Rating | Explanation |
| :--- | :--- | :--- |
| Large Language Models (LLMs) | A | I can independently build applications using existing LLMs, prompt engineering, and RAG systems. |
| Artificial Intelligence (AI) | A | I have practical experience building AI-based applications, automated workflows, and research agents. |
| Machine Learning (ML) | B | I understand fundamental ML concepts, data preprocessing, model training, and evaluation, but would need guidance for more complex problems. |
| Deep Learning | B | I understand neural network fundamentals and have experience using pretrained models. I am still improving my knowledge of developing and training complex models. |

My current strengths are in applying existing AI models to practical software problems, integrating APIs, and building end-to-end AI applications rather than training large models from scratch.

---

## 2. Key Architectural Components of an LLM-Based Chatbot

When a chatbot needs to answer questions over private or domain-specific documents, connecting a UI directly to an LLM is not enough. A Retrieval-Augmented Generation (RAG) architecture lets the system retrieve relevant context before generating an answer.

### Architecture Diagram

```mermaid
flowchart LR
    UI["User Interface"] --> API["Backend API (FastAPI)"]
    API --> Hist["Conversation History"]
    API --> Emb["Embedding Model"]
    Emb --> VDB["Vector Database (Qdrant)"]
    KB["Knowledge Base (PDF, CSV, Web, SQL)"] --> Proc["Data Processing & Chunking"]
    Proc --> Emb
    VDB --> Ret["Top-K Retrieval"]
    Ret --> LLM["Large Language Model"]
    Hist --> LLM
    LLM --> UI
```

### Key Components

1. **User Interface:** Accepts user questions and displays answers (web app, mobile app, or chat widget).
2. **Backend API:** Coordinates requests, validation, retrieval, and LLM calls (e.g., FastAPI in Python).
3. **Knowledge Base:** Stores source material such as company policies, PDFs, databases, or documentation.
4. **Data Processing & Chunking:** Extracts clean text and splits large documents into smaller chunks so only relevant sections are retrieved.
5. **Embedding Model:** Converts text chunks and user queries into numerical vectors that capture semantic meaning.
6. **Vector Database & Retrieval:** Stores vectors and metadata, then finds the closest matching chunks for a query.
7. **Large Language Model (LLM):** Generates a grounded response using the retrieved context and the user's question.
8. **Conversation History:** Preserves recent turns so follow-up questions work naturally.
9. **Monitoring & Evaluation:** Checks answer accuracy, grounding, and fallback behavior when no relevant context is found.

### Example

If an employee asks, *"How many casual leaves am I allowed to take in a year?"*, the chatbot embeds the question, retrieves the leave policy chunk from the vector database, and passes it to the LLM to generate a cited answer. If the policy changes, only the knowledge base needs to be re-ingested—no model retraining is required.

---

## 3. Vector Databases & Choosing One for a Hypothetical Problem

### What Is a Vector Database?

A vector database stores numerical embeddings alongside metadata so an application can search by **semantic similarity** (meaning) rather than exact keyword or SQL matches. For example, *"How can I reset my password?"* and *"I forgot my login credentials"* share few words, yet their vectors sit close together in embedding space (measured with metrics like cosine similarity).

| Feature | Traditional Database | Vector Database |
| :--- | :--- | :--- |
| Data | Structured rows and columns | High-dimensional vectors + metadata |
| Search | Exact values, ranges, `JOIN`s | Nearest-neighbor semantic similarity |
| Example | Find employee by `employee_id` | Find policy sections related to a question |
| Tools | SQLite, PostgreSQL | Qdrant, Chroma, Pinecone |

### Hypothetical Problem

A company has thousands of internal documents—employee policies, training materials, technical manuals, and FAQs—and wants an internal AI assistant that answers employee questions in natural language.

### My Choice: Qdrant

I would choose **Qdrant** for this problem because:

- **Open-source & self-hostable:** Can run inside company infrastructure without mandatory SaaS lock-in.
- **Local-to-production path:** Supports embedded local disk mode for development and a dedicated server for production.
- **Metadata filtering:** Allows filtering by department, document type, or access role alongside vector similarity.
- **Clean Python integration:** Works directly with FastAPI and local or hosted embedding models.

| Option | Strength | When I Would Choose It |
| :--- | :--- | :--- |
| **Qdrant** | Self-hosting, metadata filtering, local + server modes | Production document-based AI applications |
| **Chroma** | Minimal setup | Quick prototypes and small experiments |
| **Pinecone** | Fully managed infrastructure | Teams wanting zero vector-DB ops |
| **pgvector** | Lives inside PostgreSQL | Apps already centered on PostgreSQL |

```mermaid
flowchart LR
    Docs["Policies, Manuals, FAQs"] --> Split["Extract & Chunk"]
    Split --> Embed["Generate Embeddings"]
    Embed --> Qdrant["Qdrant (Vectors + Metadata)"]
    Qdrant --> Answer["Retrieve + Grounded LLM Answer"]
```

In production, I would pair Qdrant metadata filters with user access controls so employees only retrieve documents they are authorized to view.

---

# Assignment 3 – Project Portfolio

## Project I Am Proud Of: Multi-Source RAG

> **Verification required:** Personal authorship, project selection, and experience claims below are carried over from the source draft and local repository inspection (`D:\multi-source-rag-app`); please confirm they reflect your own experience before submitting.

**GitHub Repository:** [github.com/AjayLohith/multi-source-rag](https://github.com/AjayLohith/multi-source-rag)

**Why it was challenging (3 lines):**
- The system had to ingest 9 different data formats (including scanned PDFs with per-page OCR fallback, CSV, SQL, DOCX, JSON, Markdown, plain text, web pages, and REST APIs) through a single unified pipeline.
- I had to coordinate SHA-256 content-addressed deduplication, local `BGE-small-en-v1.5` embeddings, SQLAlchemy persistence, and Qdrant vector search with a zero-crash dual-runtime fallback (SQLite/PostgreSQL and disk/server Qdrant).
- Enforcing strict context grounding with source citations, Dead Letter Queue error handling, and 37 automated tests made it much more demanding than a basic LLM wrapper.
