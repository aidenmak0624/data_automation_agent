# PDF Company Sorter

An AI-powered document management system that automatically identifies company names from PDF documents and organizes them into company-specific folders using Google Gemini AI.

## Features

- **AI Company Detection**: Automatically identifies company names from PDF content
- **Smart Organization**: Sorts documents into company-specific folders
- **Database Tracking**: SQLite database for document metadata and statistics
- **Web Interface**: User-friendly Streamlit dashboard
- **Confidence Scoring**: AI provides confidence levels for each detection

## How It Works

1. Upload a PDF document through the web interface
2. AI extracts text and analyzes content to identify the company
3. Document is automatically saved to the appropriate company folder
4. Database records filename, size, pages, and AI confidence score
5. View organized documents by company or browse all files

## Installation

```bash
pip install streamlit google-generativeai PyPDF2 python-dotenv reportlab
```

Create `.env` file:
```
GOOGLE_API_KEY=your_api_key_here
```

## Usage

```bash
streamlit run app.py
```

Upload PDFs and let AI automatically sort them by company.

## Tech Stack

- **Streamlit**: Web-based user interface and dashboard
- **Google Gemini 2.5 Pro**: AI model for intelligent company detection
- **SQLite**: Lightweight database for document tracking
- **PyPDF2**: PDF text extraction and processing
