from pathlib import Path #Path objects provide convenient filesystem operations
from typing import Iterable
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader,TextLoader
from docx import Document as DocxDocument # we are making this alias name DocxDocument to avoid naming collision between langchain document and docx documnet
from docx.text.paragraph import Paragraph
from docx.table import Table 
from langchain_text_splitters import RecursiveCharacterTextSplitter


SUPPORTED = {".txt",".pdf",".md",".docx"}

def load_file(path: Path) -> list[Document]:
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        return PyPDFLoader(str(path)).load()
    if suffix in {".txt",".md"}:
        return TextLoader(str(path),encoding="utf-8").load()
    if suffix == ".docx":
        doc = DocxDocument(str(path)) #This does not convert DOCX into LangChain Documents. It opens the Word file and creates a python-docx document object
        #text = "\n".join(p.text for p in doc.paragraphs if p.text.strip()) # this if p.text.strip() checks if the sentence is meaningfull or not like if p.text="   " so this only has space so when we do if p.text.strip() if it only has spaces then all the spaces will be removed by strip() and this if condition will be false and p.text is not generated and the order it follows is for each iteration of loop first it check if condition then based on candition true/false it yields p.text which we wrote in beining
        text = "\n".join(extract_docx_content(doc)) # this function does section aware recursive documentation
        return [Document(page_content=text,metadata={"source":str(path)})] # we can't use textLoader here as textLoader expects a txt file not a naive string check above .

    raise ValueError(f"Unsupported file type: {suffix}")

def extract_docx_content(container) -> list[str]:
    # with this function we are doing section aware documentation , to be more precise "section aware recursive documentation"
    # if in a docx we have a paragraph text then we add it in our content then if we get a table we will also add table content below that paragraph. Everything sequentially !

    content = []

    for block in container.iter_inner_content(): # iter_inner_content It is a method provided by python-docx

        # if block is a paragraph
        if isinstance(block,Paragraph):
            if block.text.strip(): # if block.text.strip() is a valid string then it will return true else false
                content.append(block.text.strip())

        # if block is a table
        elif isinstance(block,Table):
            for row in block.rows:
                row_content = []
                for cell in row:
                    cell_text = " ".join(extract_docx_content(cell)) # recursively calling extract_docx_content if the cell is a paragraph then it will be added with above condition and if it is again a table then it will follow typical recursion
                    row_content.append(cell_text) # row content is also a list of string which we have created temporarily

                if any(row_content):
                    content.append(" | ".join(row_content)) # row content is a list of string, so usme jitna bhi cell text hai sabko ek string bana do with delimeter has | and then append it into content. and same all rows isi tarah se append ho jayegi and content has now become list[str] what we have to return

    return content
                    

def chunk_documents(docs: Iterable[Document]) -> list[Document]:
    splitter = RecursiveCharacterTextSplitter(chunk_size=900, chunk_overlap=120,add_start_index=True,separators=["\n\n","\n"," ",""])
    return splitter.split_documents(list(docs))