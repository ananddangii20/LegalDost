# 📜 LegalDost AI

**Your Intelligent Legal Document Analyzer Powered by AI**

LegalDost AI is a cutting-edge application that leverages artificial intelligence to analyze legal documents, identify risks, extract key clauses, and answer questions about contracts instantly. No more manually reading through lengthy legal documents—let AI do the heavy lifting!

---

## ✨ Key Features

- **📄 Smart PDF Analysis**: Upload contracts and legal documents in PDF format
- **⚠️ Risk Identification**: Automatically detect and highlight potential risks and red flags
- **🔍 Clause Extraction**: Identify and extract important clauses and terms
- **📊 Risk Scoring**: Get a risk score (0-100) for each document to understand overall document safety
- **💬 Chat with Your Contract**: Ask questions about your document and get instant answers powered by AI
- **📋 Playbook Comparison**: Compare your contract against standard templates/playbooks to identify deviations
- **🎨 Modern Interface**: Beautiful, intuitive UI built with Streamlit

---

## 🚀 Getting Started

### Prerequisites

Before you begin, make sure you have:
- **Python 3.8+** installed on your system
- A **Groq API Key** (get it free from [console.groq.com](https://console.groq.com))

### Installation

1. **Clone or Download the Project**
   ```bash
   cd LegalDost
   ```

2. **Create a Virtual Environment** (Recommended)
   ```bash
   # On Windows
   python -m venv .venv
   .venv\Scripts\activate

   # On macOS/Linux
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set Up Your API Key**
   
   Create a `.env` file in the project root directory:
   ```
   GROQ_API_KEY=your_api_key_here
   MODEL_NAME=llama-3.3-70b-versatile
   ```
   
   Replace `your_api_key_here` with your actual Groq API key.

5. **Run the Application**
   ```bash
   streamlit run app.py
   ```
   
   The app will open in your browser at `http://localhost:8501`

---

## 📖 How to Use

### Step 1: Upload a Contract
- Click the upload button and select a PDF file containing the legal document you want to analyze
- Wait for the AI to process and extract text from your document

### Step 2: View Analysis Results
The app will automatically generate:
- **Summary**: A brief overview of the document
- **Risk Assessment**: Identified risks with severity indicators
- **Key Clauses**: Important terms and conditions extracted from the contract
- **Risk Score**: An overall risk rating (higher = riskier)

### Step 3: Ask Questions (Optional)
Use the chat feature to:
- Ask specific questions about clauses
- Get clarification on terms
- Understand obligations and responsibilities
- Get AI-powered legal insights

### Step 4: Compare with Playbook (Optional)
- Upload a standard template or playbook
- The app will highlight differences and deviations
- Identify where your contract differs from best practices

---

## 📁 Project Structure

```
LegalDost/
├── app.py                 # Main Streamlit application
├── config.py              # Configuration and API settings
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables (create this)
├── components/
│   └── ui.py             # UI components and styling
├── data/                  # Storage for uploaded files
├── utils/
│   ├── pdf_parser.py     # PDF text extraction
│   ├── analyzer.py       # Contract analysis logic
│   └── llm.py            # AI/LLM integration
└── README.md             # This file
```

---

## 🔧 Configuration

The application uses the following environment variables (in `.env`):

| Variable | Description | Default |
|----------|-------------|---------|
| `GROQ_API_KEY` | Your Groq API authentication key | Required |
| `MODEL_NAME` | LLM model to use for analysis | `llama-3.3-70b-versatile` |

### Getting Your Groq API Key

1. Visit [console.groq.com](https://console.groq.com)
2. Sign up for a free account
3. Navigate to API Keys section
4. Create a new API key
5. Copy and paste it in your `.env` file

---

## 📦 Dependencies

The project uses the following Python libraries:

- **streamlit** - Web framework for the UI
- **pdfplumber** - PDF text extraction
- **pymupdf** - Alternative PDF processing
- **groq** - AI/LLM API client
- **python-dotenv** - Environment variable management
- **matplotlib** - Data visualization

---

## 🎯 Use Cases

✅ **Corporate Lawyers** - Quickly analyze contracts before negotiations  
✅ **Business Teams** - Understand key terms and risks in vendor agreements  
✅ **Startups** - Review investor agreements and term sheets  
✅ **Individuals** - Understand legal documents before signing  
✅ **Compliance Teams** - Identify non-compliant clauses  

---

## ⚡ Tips for Best Results

1. **Clear PDFs**: Use well-formatted PDFs for best text extraction
2. **File Size**: Keep documents under 50MB for optimal performance
3. **Specific Questions**: Ask targeted questions about specific clauses
4. **Comparison**: Use playbook comparison for consistency checking
5. **Verify Results**: Always have a legal professional review AI recommendations

---

## ⚠️ Disclaimer

**Important**: LegalDost AI is a supplementary tool designed to assist with document review. It is NOT a substitute for professional legal advice. Always consult with qualified legal professionals before making decisions based on this analysis.

---

## 🐛 Troubleshooting

### "API Key not found" Error
- Make sure your `.env` file exists in the project root
- Verify your GROQ_API_KEY is correctly set
- Check that you have valid internet connection

### "PDF extraction failed"
- Try uploading a different PDF
- Ensure the PDF is not corrupted
- Check if the PDF contains scanned images (OCR required)

### "App runs slowly"
- Larger documents take longer to analyze
- Check your internet connection
- Try with a smaller document first

### Port 8501 already in use
```bash
streamlit run app.py --server.port 8502
```

---

## 🤝 Contributing

We welcome contributions! To improve LegalDost:

1. Test the application with different document types
2. Report bugs or feature requests
3. Suggest improvements to the UI or analysis logic

---

## 📄 License

This project is provided as-is for educational and commercial use.

---

## 📧 Support

For questions or issues:
- Check the troubleshooting section above
- Review the code comments for technical details
- Ensure your dependencies are up to date: `pip install --upgrade -r requirements.txt`

---

## 🚀 Future Enhancements

- 🔐 Support for encrypted/password-protected PDFs
- 🌍 Multi-language contract analysis
- 📊 Advanced visualizations and charts
- 💾 Document history and version tracking
- 🔗 Integration with document management systems

---

**Made with ❤️ by Anand Dangi**

Happy analyzing! 🎉
