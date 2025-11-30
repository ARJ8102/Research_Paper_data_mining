### 📄 Here is your complete `README.md` — polished & deployment-ready

Copy → paste into root of your repo before pushing.

---

## `README.md`

```markdown
# 🧪 PFAS Nanofiber Research Paper Extractor  
### Automated PDF → Structured Dataset Builder (GPT-Powered)

This tool extracts scientific parameters from PFAS nanofiber adsorption research papers and converts them directly into **clean CSV format**, ready for statistical analysis, modeling, or meta-review work.

Upload papers → select fields → extract → done.

---

## 🚀 Features

| Capability | Status |
|---|:---:|
| Upload multiple PDFs | ✔ |
| Extract any fields user selects | ✔ |
| Outputs clean CSV table | ✔ |
| GPT-4o-mini powered | ✔ |
| Preserves units, numbers, values safely | ✔ |
| Expandable to summaries, multi-LLM, Gemini, Llama3 | 🔥 In Roadmap |

---

## 📂 Project Structure

```

pfas_paper_extractor/
│
├─ data/
│   ├─ pdfs/                   # user-uploaded papers
│   └─ outputs/                # extracted CSV results
│
├─ src/
│   ├─ ingest/                 # PDF parsing layer
│   │   └─ pdf_loader.py
│   │
│   ├─ llm_agents/             # GPT-4o mini extractor
│   │   └─ gpt_agent.py
│   │
│   ├─ pipeline/               # main processing engine
│   │   ├─ extractor.py
│   │   └─ writer.py
│   │
│   └─ ui/                     # Streamlit Web UI
│       └─ app_streamlit.py
│
├─ .env                        # 🔒 contains OpenAI key (not committed)
└─ requirements.txt

```

---

## 🏃 Usage Guide

### 1️⃣ Install / Create environment
```

pip install -r requirements.txt

```

### 2️⃣ Add your OpenAI key to `.env`
```

OPENAI_API_KEY=xxxxxx

```

### 3️⃣ Launch Web UI
```

streamlit run src/ui/app_streamlit.py

```

### 4️⃣ Use Extractor

1. Choose fields to extract (fiber diameter, kV, pH, etc.)
2. Upload one or more PDF papers
3. Click **Extract & Generate CSV**
4. CSV saved to `/data/outputs/`

---

## 📊 Example Output

| id | fiber_diameter_nm | voltage_kV | pH | temperature_C | spinning_time_h |
|---|---:|---:|---:|---:|---:|
| p26 | null | 4 | 4 | null | 0.16 |
| p25 | 67 | 23 | 7 | 40 | 4 |
| ... | ... | ... | ... | ... | ...

---

## 🔥 Roadmap

| Feature | Planned |
|---|:---:|
| Chunk-based extraction for 50+ page PDFs | 🟢 Next step |
| Multi-model support (GPT-4o + Gemini + Llama3) | 🟡 |
| Summary generator for each paper | 🟡 |
| Confidence scoring + post-validation | 🟡 |
| Full 200-paper batch ingestion | 🟢 Ready after chunking |

---

### ⚠️ Security Note  
`.env` is git-ignored. Never expose keys publicly.

---

### ⭐ Want to improve extraction accuracy?

Run next:

```

enable chunking 🔥

```

This will upgrade the engine to handle large PDFs, reduce cost dramatically, and prepare it for 150–300 paper batch runs.

---

Maintained by **@ARJ8102**  
Let’s build the largest PFAS nanofiber knowledgebase ever. 🚀
```

---

