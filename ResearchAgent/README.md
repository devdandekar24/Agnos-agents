# 🧠 Multi-Agent AI Researcher

A Streamlit application that uses a **multi-agent architecture** to research topics from **HackerNews, the web, and articles**, then generate structured reports, blog content, or summaries.

Built with **Agno agents + Groq models**.

---

## 🚀 Features

* 🤖 Multi-agent coordination (researcher, web searcher, article reader)
* 📰 Fetch top HackerNews stories
* 🌐 Web search for additional context
* 📄 Read article URLs automatically
* 🧩 Team orchestration to produce a final report
* 🪵 Debug mode to inspect tool usage and agent reasoning
* ⚡ Streamlit UI for quick interaction

---

## 🧱 Architecture

### Agents

**1. HackerNews Researcher**

* Retrieves top stories from HackerNews
* Returns titles and URLs

**2. Web Searcher**

* Uses DuckDuckGo to gather context
* Adds time awareness

**3. Article Reader**

* Extracts content from URLs using Newspaper4k

### Team Coordinator

The team:

* Chooses which agent to delegate to
* Limits repeated searches
* Synthesizes outputs into a final report

---

## 🛠 Tech Stack

* Python
* Streamlit
* Agno (Agents + Teams)
* Groq LLMs
* DuckDuckGo Tools
* HackerNews Tools
* Newspaper4k

---

## 📦 Installation

```bash
git clone <your-repo>
cd <your-repo>

python -m venv myenv
myenv\Scripts\activate   # Windows
# source myenv/bin/activate  # Mac/Linux

pip install -r requirements.txt
```

---

## 🔑 Environment Setup

You need a **Groq API key**.

Create a `.env` file:

```
GROQ_API_KEY=your_key_here
```

Or enter the key directly in the Streamlit UI.

⚠️ Never commit `.env`.

---

## ▶️ Run the App

```bash
streamlit run research_agent.py
```

Open the browser and enter a query like:

* `Write a report on OpenClaw`
* `Top HackerNews stories about AI agents`
* `Explain Grok using latest news`

---

## 🧪 Example Workflow

1. User enters a topic
2. Team delegates to HackerNews researcher
3. Web search adds context
4. Article reader extracts content
5. Team generates final report

---

## ⚙️ Configuration Notes

* Debug mode shows tool calls and delegation
* Team limits iterations to avoid search loops
* Instructions restrict tool hallucination

---

## 📈 Future Improvements

* Streaming responses
* Memory between runs
* Caching search results
* PDF export
* Chat-style interface
* Observability dashboard
* Deterministic tool routing

---

## 🧠 Why This Project Matters

This project demonstrates:

* Multi-agent orchestration
* Tool-augmented reasoning
* Research agent design patterns
* Handling LLM tool hallucination
* Practical production concerns (loop control, context limits)

---

## 📜 License

MIT

---

## 🙌 Acknowledgements

* Agno framework
* Groq inference platform
* HackerNews API
* DuckDuckGo search
