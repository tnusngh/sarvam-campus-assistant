# Sarvam Campus Assistant

A Python-based AI assistant powered by Sarvam AI's language models, specifically designed to help with information about Sarvam Campus - Sarvam AI's university initiative.

## About Sarvam Campus

Sarvam Campus is Sarvam AI's day of talks, technical sessions, workshops, and live hackathons at colleges across India, launched around Independence Day 2026. Universities can host a visit by emailing [campus@sarvam.ai](mailto:campus@sarvam.ai).

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- A Sarvam AI API subscription key

## Installation

### 1. Clone or Download the Project

```bash
cd c:\Projects\sarvam-campus-assistant
```

### 2. Create a Virtual Environment (Recommended)

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install sarvamai python-dotenv
```

## Configuration

### 1. Get Your Sarvam API Key

Visit the [Sarvam AI Platform](https://sarvam.ai) and obtain your API subscription key.

### 2. Create Environment File

Create a `.env` file in the project directory and add your API key:

```bash
# .env
SARVAM_API_KEY=your_api_key_here
```

**Note:** Make sure to add `.env` to your `.gitignore` to keep your API key secure.

## Running the Assistant

### Basic Usage

Run the assistant script with:

```bash
python assistant.py
```

This will:
1. Load your API key from the `.env` file
2. Initialize the Sarvam AI client with the `sarvam-105b` model
3. Send a sample query in Hindi asking about bringing Sarvam Campus to a college
4. Print the AI-generated response

### Example Output

The assistant will respond to queries in multiple languages including English, Hindi, and other Indian languages.

Sample query: "Hamare college mein Sarvam Campus kaise laa sakte hain?"
(Translation: "How can we bring Sarvam Campus to our college?")

## Customizing the Assistant

Edit `assistant.py` to:

1. **Change the query**: Modify the content in the `messages` list:
```python
{"role": "user", "content": "Your custom question here"}
```

2. **Change the system prompt**: Update the system message to customize the assistant's behavior:
```python
{"role": "system", "content": "Your custom system prompt here"}
```

3. **Use different models**: Replace `"sarvam-105b"` with other available Sarvam AI models

## Project Structure

```
sarvam-campus-assistant/
├── assistant.py          # Main assistant script
├── .env                  # Environment variables (create this)
├── README.md             # This file
└── venv/                 # Virtual environment (optional)
```

## Troubleshooting

### Module Not Found Error
If you get `ModuleNotFoundError: No module named 'sarvamai'`:
```bash
pip install sarvamai python-dotenv
```

### API Key Error
- Verify your `.env` file is in the project root directory
- Check that `SARVAM_API_KEY` is set correctly
- Ensure your API key is valid and active on the Sarvam AI platform

### Connection Issues
- Check your internet connection
- Verify the Sarvam AI service is operational
- Check API rate limits on your subscription

## Resources

- [Sarvam AI Documentation](https://docs.sarvam.ai)
- [Sarvam Campus Official Page](https://sarvam.ai/campus)
- Contact: [campus@sarvam.ai](mailto:campus@sarvam.ai)

## License

This project is part of the Sarvam Campus initiative.
