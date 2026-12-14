import os
#pillow library
from PIL import Image
from PIL.TiffImagePlugin import IFDRational
#imports the key pairs of the image properties i can extract
from PIL.ExifTags import TAGS,GPSTAGS
#imports the library used to read metadata from word docs
from docx import Document
#imports the library used to read metadata from pdfs
from pypdf import PdfReader
#imports the library used to read metadata from audio files
from tinytag import TinyTag

def cleanValue(value):
	if isinstance(value, IFDRational):
		return float(value)
	if isinstance(value, tuple):
		return [cleanValue(v) for v in value]
	return value

def extractImg(path):#function ot get metadata from images
	importantExif = {#the fields i actually want
		11: 'ProcessingSoftware',
		269: 'DocumentName',
		270: 'ImageDescription',
		305: 'Software',
		306: 'DateTime',
		315: 'Artist',
		316: 'HostComputer',
		34853: 'GPSInfo',
		36867: 'DateTimeOriginal',
		36868: 'DateTimeDigitized',
		50827: 'OriginalRawFileName',
		50828: 'OriginalRawFileData',
		50936: 'ProfileName'
    	}

	metaData = {}

	currentImg = Image.open(path)
	exifData = currentImg._getexif()

	if exifData is None:
		return "No metadata found."

	for tag, value in exifData.items():
		if tag in importantExif:
			decoded = TAGS.get(tag, tag)

			if decoded == "GPSInfo":
				gpsInfo = {}

				for gpsTag, gpsValue in value.items():
					gpsDecoded = GPSTAGS.get(gpsTag, gpsTag)
					gpsInfo[gpsDecoded] = cleanValue(gpsValue)

				metaData["GPSInfo"] = gpsInfo

			else:
				metaData[decoded] = cleanValue(value)

	return metaData


def extractDocx(path): #function for extracting the metadata of a docx file
	metaData = {}
	currentDoc = Document(path)
	corePropertiesData = currentDoc.core_properties
	if corePropertiesData is None:
		return('No meta data found.')
		

	metaData = {
	'Title':corePropertiesData.title,
	'Author':corePropertiesData.author,
	'Created':corePropertiesData.created,
	'Last_modified_by':corePropertiesData.last_modified_by,
	'Last_printed':corePropertiesData.last_printed,
	'Modified':corePropertiesData.modified,
	'Revision':corePropertiesData.revision,
	'Identifier':corePropertiesData.identifier,
	'Version':corePropertiesData.version,
	'Language':corePropertiesData.language,
	}
	
	return metaData
	
def extractPdf(path): #function for extracting the metadata of a docx file
	metaData = {}
	currentPdf = PdfReader(path)
	pdfData = currentPdf.metadata
	if pdfData is None:
		return('No meta data found.')
		
	metaData ={
	'Title':pdfData.title,
	'Author':pdfData.author,
	'Subject':pdfData.subject,
	'Creator':pdfData.creator,
	'Producer':pdfData.producer,
	'Creation_date':pdfData.creation_date,
	'Modification_date':pdfData.modification_date,
	}
	
	return metaData
	
def extractAud(path):#function for extracting metadata of a audio file
	currentAud = TinyTag.get(path)
	auddata = currentAud.as_dict()
	if auddata is None:
		return ('No meta data found.')
	return auddata


#extractImg(r"c:\Users\natee\meta-data-extractor\temp_holder\DSCN0021.jpg")
#extractDocx(r"C:\Users\natee\OneDrive\cs research list.docx")
#extractPdf(r"C:\Users\natee\OneDrive\Pictures\NASA Space Apps Challenge.pdf")
#extractAud(r"C:\Users\natee\Music\Jazz at Mladost Club - C-mol blues.mp3")
