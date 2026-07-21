from odf.opendocument import OpenDocumentText
from odf.style import *
from odf.text import *
from odf.draw import Frame, Image
from datetime import datetime
import hashlib

print('''
#######################################################################################################################
                                                                                                                   
\tThis script takes all jpg and png files from the InputFiles folder and creates a technical  
\tprotocol from them. The result file is in odt file format and meets the standard  
\trequirements for the technical documentation in digital forensics investigations when exported to pdf.                                            
                                                                                                                   
\tAuthor: Sandra Liedtke, Version 1 2026.                                                                                 
                                                                                                                  
#######################################################################################################################
    ''')

input('\nPress ENTER to continue...')


# read files from input folder
input_folder = './InputFiles/'
if not os.path.exists(input_folder):
    print('Folder with input files does not exist! Make sure the folder is named "InputFiles" and contains relevant data')
    exit()
else:
    input_files = [os.path.join(input_folder, file) for file in os.listdir(input_folder)]


# create odt document template
doc = OpenDocumentText()
s = doc.styles


# Get the system local time and its timezone for later
sys_timezone = datetime.now().astimezone().tzinfo

# Add a Header
header = Style(name="Header", family="paragraph")
header.addElement(TextProperties(attributes={'fontsize':"10pt", 'fontfamily':"Liberation Sans Narrow", 'fontstyle':"italic"}))
s.addElement(header)
# this name will be displayed in the report header and also in the metadata.txt
investigators_name = str(input("Please enter the forensic investigator's name to be displayed: "))
header_text = "Document generated on " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + " " + str(sys_timezone) + " by " + investigators_name + ". "
header_text += "Generation done using script https://github.com/S-L1/forensic-docu-automation. "
header_text += "Please also see the metadata.txt file for metadata and hash values of the technical documentation odt file."
header_elem = P(stylename=header, text=header_text)
doc.text.addElement(header_elem)

# Document Title
case_pseudo = str(input("Please enter the number or pseudonym of the case: "))
title = Style(name="Title", family="paragraph")
title.addElement(TextProperties(attributes={'fontsize':"24pt",'fontfamily':"Liberation Sans", 'fontweight':"bold", 'fontvariant':"small-caps"}))
headline=H(outlinelevel=0, stylename=title, text="Technical Documentation on Case " + case_pseudo)
doc.text.addElement(headline)

# create style
paragraph = Style(name="Paragraph", family="paragraph")
paragraph.addElement(TextProperties(attributes={'fontsize':"10pt", 'fontfamily':"Liberation Sans"}))
s.addElement(paragraph)


# sort list of input files alphabetically
input_files.sort()
# add screenshots as content to the docu - use the screenshot name as description
for file in input_files:
    # add the image
    p = P()
    doc.text.addElement(p)
    photoframe = Frame(width="500pt", height="250pt")
    href = doc.addPicture(file)
    photoframe.addElement(Image(href=href))
    p.addElement(photoframe)
    # add the metadata of the image
    desc = file.split('/')[-1].split('.')[0]
    desc_elem = P(stylename=paragraph, text='Picture ' + str(desc))
    doc.text.addElement(desc_elem)
    img_path = os.path.abspath(file)
    path_elem = P(stylename=paragraph, text='Picture Location: ' + img_path)
    doc.text.addElement(path_elem)
    img_size = os.path.getsize(file)
    desc_elem = P(stylename=paragraph, text='Size: ' + str(img_size) + " bytes")
    doc.text.addElement(desc_elem)
    try:
        b_time = datetime.strftime(datetime.fromtimestamp(os.stat(file).st_birthtime), "%Y-%m-%d %H:%M:%S") + " " + str(sys_timezone)
    except:
        b_time = 'Not existing on investigation file system'
    btime_elem = P(stylename=paragraph, text='Birth Time: ' + b_time)
    doc.text.addElement(btime_elem)
    m_time = datetime.strftime(datetime.fromtimestamp(os.stat(file).st_mtime), "%Y-%m-%d %H:%M:%S") + " " + str(sys_timezone)
    mtime_elem = P(stylename=paragraph, text='Modified Time: ' + m_time)
    doc.text.addElement(mtime_elem)
    c_time = datetime.strftime(datetime.fromtimestamp(os.stat(file).st_ctime), "%Y-%m-%d %H:%M:%S") + " " + str(sys_timezone)
    ctime_elem = P(stylename=paragraph, text='Change Time: ' + c_time)
    doc.text.addElement(ctime_elem)
    a_time = datetime.strftime(datetime.fromtimestamp(os.stat(file).st_atime), "%Y-%m-%d %H:%M:%S") + " " + str(sys_timezone)
    atime_elem = P(stylename=paragraph, text='Access Time: ' + a_time)
    doc.text.addElement(atime_elem)
    img_md5 = str(hashlib.md5(open(file,'rb').read()).hexdigest())
    md5_elem = P(stylename=paragraph, text='MD5: ' + img_md5)
    doc.text.addElement(md5_elem)
    img_sha1 = str(hashlib.sha1(open(file,'rb').read()).hexdigest())
    sha1_elem = P(stylename=paragraph, text='SHA1: ' + img_sha1)
    doc.text.addElement(sha1_elem)
    img_sha256 = str(hashlib.sha256(open(file,'rb').read()).hexdigest())
    sha256_elem = P(stylename=paragraph, text='SHA256: ' + img_sha256)
    doc.text.addElement(sha256_elem)
    elem = P(stylename=paragraph, text='')
    doc.text.addElement(elem)


# create ODT document with technical documentation
os.mkdir('./TechnicalDocumentation/') if not os.path.exists('./TechnicalDocumentation/') else False
doc.save("./TechnicalDocumentation/" + case_pseudo + "_TechnicalProtocol.odt", addsuffix=False)

# create metadata file for ODT documentation
technical_docu_file = "./TechnicalDocumentation/" + case_pseudo + "_TechnicalProtocol.odt"
# create metadata file
metadata = 'Case Number/Name: ' + case_pseudo
metadata += '\nForensic Investigator: ' + investigators_name
metadata += '\n\nTechnical Document Details: ' + case_pseudo + "_TechnicalProtocol.odt"
metadata += '\nFull Path: ' + os.path.abspath(technical_docu_file)
metadata += '\nFile Size: ' + str(os.path.getsize(technical_docu_file)) + " bytes"
try:
    metadata += '\nBirth Time: ' + datetime.strftime(datetime.fromtimestamp(os.stat(technical_docu_file).st_birthtime), "%Y-%m-%d %H:%M:%S") + " " + str(sys_timezone)
except:
    metadata += '\nBirth Time: ' + 'Not existing on investigation file system'
metadata += '\nModified Time: ' + datetime.strftime(datetime.fromtimestamp(os.stat(technical_docu_file).st_mtime), "%Y-%m-%d %H:%M:%S") + " " + str(sys_timezone)
metadata += '\nChange Time: ' + datetime.strftime(datetime.fromtimestamp(os.stat(technical_docu_file).st_ctime), "%Y-%m-%d %H:%M:%S") + " " + str(sys_timezone)
metadata += '\nAccess Time: ' + datetime.strftime(datetime.fromtimestamp(os.stat(technical_docu_file).st_atime), "%Y-%m-%d %H:%M:%S") + " " + str(sys_timezone)
metadata += '\n\nFile Hashes of the ODT File:'
metadata += '\nMD5: ' + str(hashlib.md5(open(technical_docu_file,'rb').read()).hexdigest())
metadata += '\nSHA1: ' + str(hashlib.sha1(open(technical_docu_file,'rb').read()).hexdigest())
metadata += '\nSHA256: ' + str(hashlib.sha256(open(technical_docu_file,'rb').read()).hexdigest())
with open('./TechnicalDocumentation/' + case_pseudo + '_TD_metadata.txt', 'w', encoding='utf-8') as metadata_file:
    metadata_file.write(metadata)

# Finished
print("Successfully finished creation of the Technical Documentation and Metadata File for Case " + case_pseudo)
