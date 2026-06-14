# Forensic Docu Automation
### Description

The Script **create_technical_protocol.py** takes all screenshots/pictures stored in the *InputFiles* folder and creates
a technical documentation which meets the requirements for a technical documentation in digital forensic investigations. <br/>
The result file is a document in ODT file format, which contains a header with the investigator's name, the url to this repo
and a reference to the metadata text file. The ODT document contains all screenshots and pictures from the input folder in
alphabetical order, taking the prefix "Picture" and then the name of the file, the absolute path location, the size of the
original file in bytes, timestamps and hash values MD5, SHA1 and SHA256.

![Resulting ODT File](/assets/ResultingODTFile.png "Resulting ODT File")

The second file contains the metadata for the ODT file, such as the Case Name, Investigator's Name, Document Name and absolute
path location to the ODT file, its size, timestamps and hash values MD5, SHA1 and SHA256.

![Content of the Metadata Textfile](/assets/ContentOfTheMetadataTextfile.png "Content of the Metadata Textfile")

### System Requirements

 - Python 3.10 or higher
 - the following libraries are imported by the script:
     - odf.opendocument
     - odf.style
     - odf.text
     - odf.draw
     - datetime
     - hashlib
 - a folder with the name *InputFiles* must be present in the directory from which the script is run and contain all screenshots/pictures added to the technical documentation
 - recommended to start the screenshot's names with a number as the script sorts them alphabetically in the document