# import pymupdf

# doc = pymupdf.open("documents/agent2.pdf") # open a document
# out = open("output.txt", "wb") # create a text output
# for page in doc: # iterate the document pages
#     text = page.get_text().encode("utf8") # get plain text (is in UTF-8)
#     out.write(text) # write text of page
#     out.write(bytes((12,))) # write page delimiter (form feed 0x0C)
# out.close()



# import pymupdf

# doc = pymupdf.open("documents/agent2.pdf")

# for page_index in range(len(doc)):
#     page = doc[page_index] 
#     page.insert_image(page.bound(),text="AHAD", overlay=False)

# doc.save("watermarked-document.pdf") 


# import pymupdf

# doc = pymupdf.open("documents/agent2.pdf")

# for page_index in range(len(doc)):
#     page = doc[page_index] 
#     page.insert_image(pymupdf.Rect(0,0,50,50),filename="documents/profile.jpg")

# doc.save("logo-document.pdf") # save

# import pymupdf

# doc = pymupdf.open("documents/a.pdf") # open main document
# attachment = pymupdf.open("documents/b.pdf") # open document you want to attach

# page = doc[0] # get the 1st page of the document
# point = pymupdf.Point(100, 100) # create the point where you want to add the attachment
# attachment_data = attachment.tobytes() # get the document byte data as a buffer

# # add the file annotation with the point, data and the file name
# file_annotation = page.add_file_annot(point, attachment_data, "attachment.pdf")

# doc.save("document-with-attachment.pdf") # save the document


from sentence_transformers import SentenceTransformer
sentences = ["This is an example sentence", "Each sentence is converted"]

model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
embeddings = model.encode(sentences)
print(type(embeddings))
