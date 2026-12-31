# AI Wedding Planner 💍

An AI-powered wedding planning assistant built with **Python, LangChain, Google Gemini, and Tavily**. It uses a multi-agent architecture to research wedding-related information and generate personalized wedding plans based on user requirements.

## ✨ Features

- **AI Wedding Planner:** Generates personalized wedding plans based on user preferences and requirements.
- **Multi-Agent Architecture:** Uses a main agent to coordinate specialized research subagents.
- **Web Research:** Integrates Tavily Search to retrieve relevant wedding-related information from the web.
- **Specialized Subagents:** Delegates research tasks to independent agents for better information gathering.
- **Gemini Integration:** Uses Google's Gemini model for intelligent reasoning and recommendations.
- **Modular Architecture:** Separates agents, prompts, models, and tools for maintainability.

## 🏗️ Architecture

The application follows a multi-agent architecture where the main wedding planner agent coordinates research tasks through specialized subagents.

```text
                  User
                    |
                    v
          Main Wedding Planner Agent
                    |
             Task Delegation
               /       \
              v         v
         SubAgent1   SubAgent2
              |         |
              v         v
          Web Search  Web Search
              |         |
              v         v
           Tavily API
              |         |
              v         v
          Research Results
               \       /
                \     /
                 v   v
          Main Wedding Planner
                    |
                    v
           Personalized Wedding Plan
                    |
                    v
                  User
```

### Agent Responsibilities

| Component | Responsibility |
|---|---|
| Main Wedding Planner Agent | Understands requirements and coordinates the planning process. |
| SubAgent1 | Researches wedding venues, locations, and accommodations. |
| SubAgent2 | Researches wedding services, vendors, and budgets. |
| Web Search Tool | Retrieves relevant information using Tavily Search. |

## 🛠️ Tech Stack

- **Language:** Python
- **AI Framework:** LangChain
- **LLM:** Google Gemini
- **Web Search:** Tavily API
- **Dependency Management:** uv
- **Environment Management:** python-dotenv

## 📁 Project Structure

```text
ai-wedding-planner/
│
├── src/
│   └── ai_wedding_planner/
│       ├── agents/
│       │   ├── main_agent.py
│       │   └── subagents.py
│       │
│       ├── models.py
│       │
│       ├── prompts.py
│       │
│       └── tools.py
│
├── .env.example
├── .env.example
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

## ⚙️ Getting Started

### Prerequisites

- Python 3.11+
- [uv](https://docs.astral.sh/uv/)
- Google Gemini API key
- Tavily API key

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-wedding-planner.git

cd ai-wedding-planner
```

### 2. Install Dependencies

```bash
uv sync
```

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Get your API keys:

- Google Gemini: https://aistudio.google.com/apikey
- Tavily: https://app.tavily.com/

### 4. Run the Application

```bash
uv run main.py
```

Enter your wedding requirements when prompted.

Example:

```text
Please enter your wedding requirements and preferences:

I am planning a wedding in Ahmedabad, Gujarat.
I want a traditional wedding for approximately 300 guests.
My budget is around ₹15 lakhs.
I need recommendations for venues, catering, decoration,
photography, and other wedding arrangements.
```

The main agent will coordinate its subagents to research relevant information and generate a personalized wedding plan.

## 🔄 How It Works

1. The application collects wedding requirements from the user.
2. The main wedding planner agent receives the requirements.
3. The main agent identifies research tasks and delegates them to specialized subagents.
4. Subagents use the Tavily search tool to gather relevant information.
5. Research results are returned to the main agent.
6. The main agent combines the findings and generates a personalized wedding plan.

## 🔐 Environment Variables

| Variable | Description |
|---|---|
| `GOOGLE_API_KEY` | API key for Google Gemini. |
| `TAVILY_API_KEY` | API key for Tavily Search. |

**Note:** Never commit your `.env` file or expose API keys in the repository.

