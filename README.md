# Trash Collection Crew

Welcome to the Trash Collection Crew project, powered by [crewAI](https://crewai.com). This project uses AI agents to automatically check Google Calendar for waste collection schedules and create fun poems about trash collection in Czech language.

## 🎯 Project Overview

This crew consists of three specialized AI agents that work together to:

1. **Calendar Expert** - Connects to Google Calendar to find waste collection events
2. **Poem Writer** - Creates short, fun poems about waste collection in Czech
3. **Poem Corrector** - Reviews and ensures poems meet quality standards

The crew automatically determines what type of waste will be collected next and creates entertaining content about it.

## 🚀 Features

- **Google Calendar Integration** - Uses MCP (Model Context Protocol) to connect to Google Calendar
- **Multi-language Support** - Specifically designed for Czech waste collection schedules
- **Creative Content Generation** - Automatically creates poems about waste collection
- **Quality Control** - Built-in review process to ensure content quality
- **Real-time Data** - Always checks for the next upcoming waste collection event

## 📋 Prerequisites

- Python >=3.10 <3.14
- Google Calendar access with waste collection events
- Google OAuth credentials for calendar access

## 🛠️ Installation

This project uses [UV](https://docs.astral.sh/uv/) for dependency management.

### 1. Install UV (if not already installed)
```bash
pip install uv
```

### 2. Install Dependencies
```bash
uv sync
```

### 3. Set up Google Calendar Access
You need to set up Google OAuth credentials for calendar access:

1. Create a Google Cloud Project
2. Enable the Google Calendar API
3. Create OAuth 2.0 credentials
4. Set the `GOOGLE_OAUTH_CREDENTIALS` environment variable to point to your credentials file

## 🏃‍♂️ Running the Project

### Run the Crew
```bash
uv run crewai run
```

### Available Commands
```bash
# Run the crew
uv run trash

# Train the crew (for development)
uv run train <iterations> <filename>

# Replay from a specific task
uv run replay <task_id>

# Test the crew
uv run test <iterations> <eval_llm>
```

## 🤖 Understanding Your Crew

### Agents

1. **Calendar Expert** (`calendar_expert`)
   - **Role**: Calendar export specialist
   - **Goal**: Find all events in the "Waste" calendar
   - **Tools**: Google Calendar MCP tools for reading calendar events
   - **Language**: Czech

2. **Poem Writer** (`poem_writer`)
   - **Role**: Poetry author
   - **Goal**: Write poems about waste collection
   - **Specialty**: Creates short, entertaining poems in Czech language

3. **Poem Corrector** (`poem_corrector`)
   - **Role**: Poetry quality controller
   - **Goal**: Review and correct poems, return for rewrite if needed
   - **Standards**: Ensures poems are in Czech, entertaining, and make sense

### Tasks

1. **Calendar Task** - Finds the next waste collection event and extracts:
   - Garbage type (e.g., "plast", "papír", "komunál")
   - Collection date in DD.MM.YYYY format

2. **Poem Task** - Creates a short poem about waste collection using calendar data

3. **Poem Corrector Task** - Reviews the poem to ensure it meets quality standards

## 📁 Project Structure

```
src/trash/
├── crew.py              # Main crew definition with agents and tasks
├── main.py              # Entry point and command handlers
├── config/
│   ├── agents.yaml      # Agent configurations
│   └── tasks.yaml       # Task definitions
└── tools/               # Custom tools (if any)
```

## 🔧 Configuration

### Agents Configuration (`src/trash/config/agents.yaml`)
Define your agents' roles, goals, and backstories in Czech language.

### Tasks Configuration (`src/trash/config/tasks.yaml`)
Configure the tasks with descriptions, expected outputs, and agent assignments.

### Environment Variables
- `GOOGLE_OAUTH_CREDENTIALS` - Path to your Google OAuth credentials file
- `OPENAI_API_KEY` - Your OpenAI API key for the AI agents

## 📝 Expected Output

The crew will output:
1. **Garbage Type**: The type of waste to be collected (e.g., "plast", "papír", "komunál")
2. **Collection Date**: The date of collection in DD.MM.YYYY format
3. **Poem**: A short, entertaining poem about the waste collection in Czech

## 🌍 Language Support

This project is specifically designed for Czech waste collection systems. The agents communicate in Czech and understand Czech calendar event names for waste types like:
- **Plast** - Plastic waste
- **Papír** - Paper waste  
- **Komunál** - General waste

## 🔗 Integration

The project integrates with:
- **Google Calendar** - For reading waste collection schedules
- **OpenAI** - For AI agent capabilities
- **MCP (Model Context Protocol)** - For secure calendar access

## 🆘 Support

For support, questions, or feedback:
- Visit [crewAI documentation](https://docs.crewai.com)
- Check the [crewAI GitHub repository](https://github.com/joaomdmoura/crewai)
- [Join the Discord community](https://discord.com/invite/X4JWnZnxPb)

## 📄 License

This project is part of the crewAI ecosystem. Please refer to crewAI's licensing terms.

---

*Let's make waste collection awareness fun and automated with the power of crewAI!* 🗑️✨