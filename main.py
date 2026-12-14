import os
from fastapi import FastAPI, UploadFile, File, Request 
from fastapi.responses import HTMLResponse 
from fastapi.templating import Jinja2Templates # to load html files
from fastapi.staticfiles import StaticFiles # to load the static files like css and javascript
from meta_data_puller import extractImg, extractDocx, extractPdf, extractAud

app = FastAPI()
#temp_path = os.path.join("temp_holder", File.filename)incase temporary holding file not found it makes one

app.mount("/static", StaticFiles(directory="static"), name="static") #gets static folder's javascript and css
pages = Jinja2Templates(directory="pages") #loads html

@app.get("/", response_class = HTMLResponse)
async def hompage(request: Request):
	return pages.TemplateResponse(
    		request=request,
    		name="homepage.html"
	)

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    temp_path = f"temp_holder/{file.filename}"

    with open(temp_path, "wb") as buffer:
        buffer.write(await file.read())

    extension = os.path.splitext(file.filename)[1].lower()

    if extension in [".jpg", ".jpeg", ".png", ".tiff"]:
        result = extractImg(temp_path)

    elif extension == ".docx":
        result = extractDocx(temp_path)

    elif extension == ".pdf":
        result = extractPdf(temp_path)

    elif extension in [".mp3", ".wav", ".flac"]:
        result = extractAud(temp_path)

    else:
        result = {"error": "Unsupported file type"}

    os.remove(temp_path)

    return result