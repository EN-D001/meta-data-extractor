Metadata Extractor

Overview
A Python application that extracts metadata from images, pdf, audio and DOCX files and displays it through a web interface built with FastAPI.

Features
- Image EXIF metadata extraction
- GPS metadata extraction
- DOCX metadata extraction
- MP3, OGG, OPUS, MP4, M4A, FLAC, WMA, and WAV metadata extraction
- File upload through a web interface
- JSON metadata output


Installation
1. Clone the repository
2. Create a virtual environment
3. Install dependencies

pip install -r requirements.txt

Running the project
uvicorn main:app --reload

Project Structure
main.py
meta_data_puller.py
static/
  app.js
  style.css
pages/ 
  homepage.html
temp_holder/

Future Improvements
- Map display for GPS coordinates
