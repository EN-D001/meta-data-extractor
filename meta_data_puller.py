import os
#pillow library
from PIL import Image
#imports the key pairs of the image properties i can extract
from PIL.ExifTags import TAGS,GPSTAGS
#imports the library used to read metadata from word docs
from docx import Document
#imports the library used to read metadata from pdfs
from pypdf import PdfReader
#imports the library used to read metadata from audio files
from tinytag import TinyTag

importantExif = { #selecting the metadata we actually want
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
50936: 'ProfileName',
}

def extractImg(path): #function for extracting the metadata of an image
	metaData = {}
	currentImg = Image.open(path) #opens the image file
	exifData = currentImg._getexif()
	if exifData is None:
		print('No meta data found.')
		return

	for tag, value in exifData.items():
		if tag in TAGS:
			if tag in importantExif:
				decoded = TAGS.get(tag, tag)
				if decoded == 'GPSInfo':
					gpsInfo = {}
					for gpsTag in value:
						gpsDecoded = GPSTAGS.get(gpsTag,gpsTag)
						print(f"{gpsDecoded}:{value[gpsTag]}")
					metaData['GPSInfo'] = gpsInfo
				else:
					print(f"{decoded}:{value}")


def extractDocx(path): #function for extracting the metadata of a docx file
	metaData = {}
	currentDoc = Document(path)
	corePropertiesData = currentDoc.core_properties
	if corePropertiesData is None:
		print('No meta data found.')
		return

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
	
	for key,value in metaData.items():
		print(f"{key}:{value}")
	
def extractpdf(path): #function for extracting the metadata of a docx file
	metaData = {}
	currentPdf = PdfReader(path)
	pdfData = currentPdf.metadata
	if pdfData is None:
		print('No meta data found.')
		return
	metaData ={
	'Title':pdfData.title,
	'Author':pdfData.author,
	'Subject':pdfData.subject,
	'Creator':pdfData.creator,
	'Producer':pdfData.producer,
	'Creation_date':pdfData.creation_date,
	'Modification_date':pdfData.modification_date,
	}
	
	for key,value in metaData.items():
		print(f"{key}:{value}")
	
def extractaud(path):
	#metadata = {}
	currentAud = TinyTag.get(path)
	auddata = currentAud.as_dict()

	for key,value in auddata.items():
		print(f"{key}:{value}")
	

#extractImg(r"c:\Users\natee\meta-data-extractor\temp_holder\DSCN0021.jpg")
#extractDocx(r"C:\Users\natee\OneDrive\cs research list.docx")
#extractpdf(r"C:\Users\natee\OneDrive\Pictures\NASA Space Apps Challenge.pdf")
extractaud(r"C:\Users\natee\Music\Jazz at Mladost Club - C-mol blues.mp3")
