import os
#pillow library
from PIL import Image
#imports the key pairs of the image properties i can extract
from PIL.ExifTags import TAGS,GPSTAGS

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

def extractImg(imageFile): #function for extracting the metadata of an image
	exif = {}
	currentImg = Image.open(imageFile) #opens the image file
	exifData = currentImg._getexif()
	if exifData is None:
		print('No EXIF data found.')
		return

	for tag, value in exifData.items():
		if tag in TAGS:
			if tag in importantExif:
				decoded = TAGS.get(tag, tag)
				if decoded == 'GPSInfo':
					gpsInfo = {}
					for gpsTag in value:
						gpsDecoded = GPSTAGS.get(gpsTag,gpsTag)
						gpsInfo[gpsDecoded] = value[gpsTag]
					exif['GPSInfo'] = gpsInfo
				else:
					exif[decoded] = value
	print(exif)

#def 

extractImg(r"C:\Users\natee\OneDrive\Pictures\DSCN0021.jpg")

