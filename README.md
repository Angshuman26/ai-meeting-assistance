<div align="center">

# 🎙️ MeetingMind AI
### AI Meeting & Video Assistant with RAG

**Turn any meeting recording or YouTube video into structured insights — then chat with it.**

</div>

---

## 📖 Overview

**MeetingMind AI** is a fully local, privacy-friendly AI pipeline that processes any audio or video source — a YouTube link, an MP4, an MP3 — and turns it into a structured meeting report in seconds. It transcribes speech locally using **OpenAI Whisper** (no audio leaves your machine), analyzes the content with **Mistral AI**, and stores chunks in a **ChromaDB** vector database so you can ask natural language questions about the meeting using a RAG pipeline.

Everything runs through a clean **Streamlit UI**, but the pipeline is fully modular and can be driven from the CLI too.

---

## ✨ Features

| Feature | Details |
|---|---|
| 🎥 **Universal Input** | YouTube URLs, MP4, MP3, WAV, M4A — anything `yt-dlp` + `ffmpeg` can handle |
| 🗣️ **Local Transcription** | English speech transcribed on-device with **OpenAI Whisper** — free, private, no API |
| 🇮🇳 **Hinglish Support** | Hindi / Hinglish audio transcribed via **Sarvam AI STT** (`saaras:v2.5`) and translated |
| 📋 **Smart Summary** | Full meeting condensed into a structured bullet-point summary |
| ✅ **Action Items** | Extracts every task with its owner and deadline (or flags "Not specified") |
| 🔑 **Key Decisions** | Identifies decisions made during the meeting as a clean numbered list |
| ❓ **Open Questions** | Surfaces unresolved questions and topics that need follow-up |
| 💬 **RAG Chat** | Ask any question about the meeting; answers are grounded in the actual transcript via **ChromaDB** |
| 📄 **Export** | Download the full report as PDF or plain TXT |

---

## 🏗️ Architecture

```
Input (YouTube URL / Local File)
        │
        ▼
┌─────────────────────┐
│   Audio Processor   │  yt-dlp + pydub + ffmpeg
│  (chunking + prep)  │
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│    Transcriber      │  Whisper (EN)  │  Sarvam STT (HI/Hinglish)
│                     │  → full transcript text
└────────┬────────────┘
         │
         ├──────────────────────────────────────┐
         ▼                                      ▼
┌─────────────────────┐             ┌───────────────────────┐
│  Analysis Pipeline  │             │    Vector Store        │
│  (LangChain LCEL)   │             │  ChromaDB + HuggingFace│
│                     │             │  Embeddings (local)    │
│  • Title            │             └────────────┬──────────┘
│  • Summary          │                          │
│  • Action Items     │                          ▼
│  • Key Decisions    │             ┌───────────────────────┐
│  • Open Questions   │             │     RAG Chain          │
└─────────────────────┘             │  Mistral AI + Chroma   │
         │                          └───────────────────────┘
         ▼
┌─────────────────────┐
│   Streamlit UI      │  Results + Chat Interface
└─────────────────────┘
```

---

## 🛠️ Tech Stack

**Frontend**
- [Streamlit](https://streamlit.io/) — interactive web UI with live pipeline progress

**Backend & Pipeline**
- [Python 3.12](https://www.python.org/)
- [LangChain LCEL](https://python.langchain.com/docs/expression_language/) — composable AI pipeline chains

**Audio & Video Processing**
- [`yt-dlp`](https://github.com/yt-dlp/yt-dlp) — download YouTube audio/video
- [`pydub`](https://github.com/jiaaro/pydub) — audio chunking and format conversion
- [`ffmpeg`](https://ffmpeg.org/) — underlying codec engine (system dependency)

**Transcription**
- [OpenAI Whisper](https://github.com/openai/whisper) — local, offline, free English STT
- [Sarvam AI](https://www.sarvam.ai/) — Hindi/Hinglish STT via `saaras:v2.5`

**AI / LLM**
- [Mistral AI](https://mistral.ai/) — `mistral-small-latest` for summarisation, extraction, and RAG answers (free tier available)

**Vector Store & Embeddings**
- [ChromaDB](https://www.trychroma.com/) — local persistent vector database
- [HuggingFace Embeddings](https://huggingface.co/) — `all-MiniLM-L6-v2`, runs locally for free

---

## 📁 Project Structure

```
meetingmind-ai/
│
├── app.py                  # Streamlit UI entry point
├── main.py                 # CLI entry point
├── requirements.txt
├── .env                    # API keys (not committed)
├── .env.example            # Template for environment variables
│
├── core/
│   ├── transcriber.py      # Whisper + Sarvam transcription logic
│   ├── summarize.py        # Title generation + summarisation chain
│   ├── extractor.py        # Action items, decisions, questions extraction
│   └── rag_engine.py       # ChromaDB vector store + RAG chain
│
├── utils/
│   └── audio_processor.py  # yt-dlp download + pydub chunking
│
└── vector_db/              # Auto-created: ChromaDB persistent store
```

---

## 📋 Prerequisites

### System: FFmpeg

FFmpeg must be installed and available on your system `PATH` before running the project.

| Platform | Command |
|---|---|
| **Windows** | `winget install Gyan.FFmpeg` |
| **macOS** | `brew install ffmpeg` |
| **Linux (Debian/Ubuntu)** | `sudo apt install ffmpeg` |

Verify it's working: `ffmpeg -version`

### API Keys

| Key | Where to get it | Used for |
|---|---|---|
| `MISTRAL_API_KEY` | [console.mistral.ai](https://console.mistral.ai/) | Summarisation, extraction, RAG answers |
| `SARVAM_API_KEY` | [app.sarvam.ai](https://app.sarvam.ai/) | Hindi/Hinglish transcription only |

> **Privacy note:** Whisper transcription and ChromaDB embeddings run 100% locally. Only the transcript text is sent to Mistral AI for analysis.

---

## 🚀 Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/meetingmind-ai.git
cd meetingmind-ai
```

### 2. Create a virtual environment (Python 3.12 recommended)

This project uses [`uv`](https://github.com/astral-sh/uv) for fast dependency resolution. Install it first if you haven't:

```bash
pip install uv
```

Then create and activate the environment:

```bash
# Create
uv venv --python 3.12

# Activate — Windows
.venv\Scripts\activate

# Activate — Mac / Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
uv pip install -r requirements.txt
```

> ⚠️ **GPU users:** If you have a CUDA-capable GPU, install the GPU build of PyTorch separately for faster Whisper transcription:
> ```bash
> pip install torch --index-url https://download.pytorch.org/whl/cu121
> ```

### 4. Configure environment variables

Copy the example file and fill in your keys:

```bash
cp .env.example .env
```

Edit `.env`:

```env
# Required — Mistral AI (summarisation, extraction, RAG)
MISTRAL_API_KEY=your_mistral_api_key_here

# Required only for Hindi / Hinglish meetings
SARVAM_API_KEY=your_sarvam_api_key_here
SARVAM_STT_MODEL=saaras:v2.5
```

---

## 💻 Usage

### Streamlit UI (recommended)

```bash
streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser. Paste a YouTube URL or local file path into the sidebar and click **Analyze Meeting**.

### CLI

```bash
python main.py
```

Follow the prompts:

```
Enter YouTube URL or local file path: https://youtube.com/watch?v=...
Language (english/hinglish): english
```

The full report is printed to stdout. After that, an interactive chat session starts — type your questions or `exit` to quit.

---

## 🌐 Supported Input Formats

| Type | Examples |
|---|---|
| **YouTube** | Any public video or playlist item URL |
| **Video** | `.mp4`, `.mkv`, `.webm`, `.mov` |
| **Audio** | `.mp3`, `.wav`, `.m4a`, `.ogg`, `.flac` |

---

## ⚙️ Configuration

You can tune pipeline behaviour by editing the constants at the top of each module:

| File | Constant | Default | Effect |
|---|---|---|---|
| `core/extractor.py` | `CHUNK_SIZE` | `3000` | Characters per chunk for large transcripts |
| `core/extractor.py` | `CHUNK_OVERLAP` | `300` | Overlap between chunks to preserve context |
| `core/rag_engine.py` | `CHUNK_SIZE` | `500` | Chunk size for vector store |
| `core/rag_engine.py` | `CHUNK_OVERLAP` | `50` | Overlap for vector store chunks |
| `core/rag_engine.py` | `K` (retriever) | `4` | Number of chunks retrieved per RAG query |

---

## 🔧 Troubleshooting

**`ffmpeg: command not found`**
Install FFmpeg and ensure it is on your system `PATH`. Restart your terminal after installation.

**`RuntimeError: CUDA out of memory`**
Whisper's larger models are memory-hungry. Switch to a smaller model (e.g. `whisper-base` or `whisper-small`) in `core/transcriber.py`.

**`ChromaDB` errors on restart**
Delete the `vector_db/` folder and re-run. It will be rebuilt from the transcript automatically.

**Sarvam transcription fails**
Confirm your `SARVAM_API_KEY` is set in `.env` and that the selected language is `hinglish`. English meetings always use local Whisper.

---

## 🤝 Contributing

Contributions are welcome! To get started:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Commit your changes: `git commit -m 'Add some feature'`
4. Push to the branch: `git push origin feature/your-feature-name`
5. Open a Pull Request

Please keep PRs focused and include a short description of what changed and why.

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<div align="center">

Built with ❤️ using Python · LangChain · Mistral AI · OpenAI Whisper · ChromaDB

</div>
