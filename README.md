# Company Interview Prep Generator

An intelligent web application that automatically generates comprehensive interview preparation materials by analyzing company websites using AI-powered content analysis. Perfect for job seekers preparing for interviews!

## 🚀 Features

- **Web Scraping**: Automatically extracts content from company landing pages and relevant sub-pages
- **AI-Powered Analysis**: Uses AI model to intelligently analyze website content
- **Smart Link Detection**: Identifies and processes relevant pages like About, Careers, Culture, Leadership pages
- **Streamlit Interface**: User-friendly web interface for easy interaction
- **Markdown Output**: Generates well-formatted interview prep materials in markdown format
- **Real-time Streaming**: Shows interview prep generation progress in real-time
- **Comprehensive Coverage**: Includes company overview, culture, leadership, interview questions, and preparation tips

## 🛠️ Technology Stack

- **Python 3.x**
- **Streamlit** - Web application framework
- **BeautifulSoup4** - Web scraping and HTML parsing
- **Requests** - HTTP library for web requests
- **OpenAI API** - Integration with Gemini AI model

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd second
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install streamlit beautifulsoup4 requests python-dotenv openai
   ```

4. **Set up environment variables**
   Create a `.env` file in the project root:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```


## 🎯 Usage

### Running the Application

1. **Start the Streamlit app**
   ```bash
   streamlit run run.py
   ```

2. **Open your browser** and navigate to the provided local URL (usually `http://localhost:8501`)

3. **Generate Interview Prep Materials**:
   - Enter the company name
   - Enter the company website URL
   - Click "Generate Interview Prep"
   - Wait for the AI to analyze the website and generate comprehensive interview preparation materials


## 🔧 How It Works

1. **Website Analysis**: The application scrapes the main company website
2. **Link Discovery**: Identifies relevant internal links (About, Careers, Culture, Leadership pages)
3. **Content Extraction**: Scrapes content from all relevant pages
4. **AI Processing**: Uses AI to analyze the content and understand the company
5. **Interview Prep Generation**: Creates comprehensive interview preparation materials

## 📁 Project Structure

```
second/
├── run.py              # Main application file
├── venv/               # Virtual environment
├── .env                # Environment variables (create this)
├── .gitignore          # Git ignore file
└── README.md           # This file
```

## 🎯 Use Cases

- **Job Seekers**: Prepare for company interviews with insider knowledge
- **Career Changers**: Understand company culture before applying
- **Students**: Research companies for internships and entry-level positions
- **Recruiters**: Prepare candidates with company-specific information
- **Career Coaches**: Provide clients with comprehensive company research

## 💡 Why This Tool?

- **Save Hours**: No more manual research across multiple company pages
- **Stay Competitive**: Get insights that other candidates might miss
- **Ask Better Questions**: Impress interviewers with informed questions
- **Culture Fit**: Understand if the company aligns with your values
- **Salary Negotiation**: Gather information about compensation and benefits

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
