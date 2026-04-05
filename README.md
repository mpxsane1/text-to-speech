# Text-to-Speech Web Application

A simple web application that converts text to speech using Google Text-to-Speech (gTTS). Built with Flask.

## Features

- **Text Input**: Enter text directly to convert to speech
- **File Upload**: Upload .txt or .pdf files to extract and convert text
- **Multi-language Support**: Choose from various languages supported by gTTS
- **Audio Playback**: Play the generated speech with word-level timings
- **Responsive UI**: Clean, modern web interface

## Prerequisites

- Python 3.7 or higher
- Internet connection (required for gTTS API)

## Installation

1. Clone or download the project files.

2. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the Flask application:

   ```bash
   python app.py
   ```

2. Open your web browser and navigate to `http://localhost:5000`

3. Enter text in the input field or upload a .txt/.pdf file

4. Select the desired language

5. Click "Speak" to generate and play the audio

## Dependencies

- Flask: Web framework
- gTTS: Google Text-to-Speech library
- mutagen: Audio metadata library
- pypdf: PDF text extraction library

## API Endpoints

- `GET /`: Main page
- `GET /languages`: Get list of supported languages
- `POST /speak`: Convert text to speech
- `POST /upload`: Upload and extract text from files

## Troubleshooting

- Ensure all dependencies are installed
- Check internet connection for TTS generation
- Supported file formats: .txt and .pdf only