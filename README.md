Adobe Stock Image Processor

A powerful Streamlit web application that uses Google's Gemini AI to automatically generate optimized titles, keywords, and descriptions for Adobe Stock image submissions.
Show Image

🚀 Features

AI-Powered Analysis: Uses Google's Gemini 1.5 Flash model for intelligent image analysis
Batch Processing: Upload and process multiple images simultaneously
Customizable Keywords: Generate 5-50 keywords per image based on your needs
Stock-Optimized Content: Creates titles, keywords, and descriptions specifically formatted for Adobe Stock
Export Results: Download generated content as text files for easy submission
Secure API Handling: API keys are handled securely and not stored permanently

📋 Requirements

Python 3.7+
Streamlit
Google Generative AI SDK
PIL (Python Imaging Library)
Valid Google Gemini AI API Key

🛠️ Installation

1. Clone the Repository
bashgit clone https://github.com/chiran-official/adobe-stock-image-processor.git
cd adobe-stock-image-processor
2. Create Virtual Environment (Recommended)
bashpython -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
3. Install Dependencies
bashpip install -r requirements.txt
4. Get Your Gemini AI API Key

Visit Google AI Studio
Create a new project or select an existing one
Generate an API key
Keep your API key secure

🚀 Usage
Running the Application
bashstreamlit run app.py
The app will open in your default web browser at http://localhost:8501
Using the App

Enter API Key: Input your Gemini AI API key in the secure field
Set Keywords Count: Choose how many keywords to generate (5-50)
Upload Images: Select one or multiple images (JPG, JPEG, PNG)
Process Images: Click the process button for each image
Download Results: Save the generated content as text files

📁 Project Structure
adobe-stock-image-processor/
│
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── LICENSE               # MIT License
├── .gitignore           # Git ignore rules
└── assets/              # Screenshots and demo images
    └── screenshot.png

🔧 Configuration

The app uses the following default settings:

Model: Google Gemini 1.5 Flash
Default Keywords: 25 per image
Supported Formats: JPG, JPEG, PNG
Max Title Length: 10 words
Description Length: 50-100 words

📝 Generated Content Format

For each processed image, the app generates:
Title

Concise and marketable (max 10 words)
SEO-optimized for Adobe Stock

Keywords

Customizable quantity (5-50 keywords)
Comma-separated format
Covers subjects, themes, styles, colors, and commercial uses

Description

Detailed explanation (50-100 words)
Includes visual details, context, mood, and commercial applications

🛡️ Security & Privacy

API keys are handled securely and only stored during the session
No images or generated content are permanently stored
All processing happens locally on your machine

🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.
Development Setup

Fork the repository
Create a feature branch (git checkout -b feature/AmazingFeature)
Commit your changes (git commit -m 'Add some AmazingFeature')
Push to the branch (git push origin feature/AmazingFeature)
Open a Pull Request

📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

🙏 Acknowledgments

Google Generative AI team for the powerful Gemini models
Streamlit team for the excellent web app framework
Adobe Stock for providing a platform for creative professionals

📞 Support

If you encounter any issues or have questions:

Check the existing Issues
Create a new issue with detailed information
Contact the developer: Chiran.S

🔄 Version History

v1.0.0 - Initial release with basic image processing functionality
Uses Gemini 1.5 Flash model for improved accuracy and speed


Created by Chiran.S | GitHub | LinkedIn
