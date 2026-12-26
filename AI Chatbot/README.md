# GEN AI Projects

A collection of small Generative AI experiments using LangChain, Streamlit, Groq, Hugging Face, FAISS, and local models.

## Included Projects

- **Streamlit Chat UI** — interactive chatbot with conversation history and token usage tracking
- **Groq Chatbot** — command-line conversational example using `openai/gpt-oss-120b`
- **Hugging Face Chat** — text generation through a Hugging Face hosted endpoint
- **Local Hugging Face Model** — example running `Qwen/Qwen2.5-0.5B-Instruct` locally
- **Embeddings** — generate embeddings with `all-MiniLM-L6-v2`
- **Cosine Similarity** — compare document embeddings in a simple example

## Project Structure

```text
.
├── app.py
├── test.py
├── requirements.txt
├── chatmodels/
│   ├── chat.py
│   ├── chatbot.py
│   ├── huggingface.py
│   └── localmodel.py
└── embeddingmodels/
    ├── huggingfacelocally_embeddings.py
    └── similarity.py
```

## Tech Stack

- Python
- LangChain and LangGraph
- Streamlit
- Groq
- Hugging Face Transformers and LangChain integrations
- FAISS
- FastAPI
- scikit-learn

## Prerequisites

- Python 3.10 or newer
- A Groq API key for the Groq examples
- A Hugging Face access token for Hugging Face Hub examples

## Installation

```bash
git clone https://github.com/<your-username>/<your-repository>.git
cd <your-repository>

python -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
pip install streamlit transformers torch scikit-learn
```

On Windows, activate the virtual environment with:

```powershell
.venv\Scripts\activate
```

## Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
HUGGINGFACEHUB_ACCESS_TOKEN=your_hugging_face_token
```

For Hugging Face integrations that read LangChain's standard environment name, `HUGGINGFACEHUB_API_TOKEN` may also be used.

> Never commit `.env`, API keys, model caches, or virtual environments to GitHub.

## Run the Streamlit App

```bash
python -m streamlit run app.py
```

Open the local URL shown in your terminal. The app provides a chat interface, displays token usage for each response, and supports `exit` to end the conversation.

## Run Other Examples

Groq chat example:

```bash
python chatmodels/chat.py
```

Interactive Groq chatbot:

```bash
python chatmodels/chatbot.py
```

Hugging Face Hub example:

```bash
python chatmodels/huggingface.py
```

Run a local Hugging Face model:

```bash
python chatmodels/localmodel.py
```

Generate embeddings:

```bash
python embeddingmodels/huggingfacelocally_embeddings.py
```

Compare cosine similarity:

```bash
python embeddingmodels/similarity.py
```

## Notes

- The Groq scripts use `openai/gpt-oss-120b` through the Groq provider.
- The local model example downloads model files from Hugging Face and may require a significant amount of disk space and memory.
- The first Hugging Face embeddings or local model run may take time while files are downloaded and cached.
- API behavior and model availability may change over time.

## License

Add a license, such as the MIT License, before publishing if you want other people to reuse this project.

## Contributing

Contributions and example improvements are welcome. Please open an issue or submit a pull request.
