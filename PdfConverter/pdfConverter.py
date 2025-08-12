import subprocess
import glob

class PDFConverter:                 #path to folder
    def convert_folder_to_pdfa(self, input_folder):
        # Get all PDF files in folder
        pdf_files = glob.glob(f"{input_folder}/*.pdf")
        
        for pdf_file in pdf_files:
            output_file = pdf_file.replace('.pdf', '_pdfa.pdf')
            
            subprocess.run([
                "gs", "-dPDFA=2", "-dBATCH", "-dNOPAUSE", 
                "-sDEVICE=pdfwrite", f"-sOutputFile={output_file}", 
                pdf_file
            ])


converter = PDFConverter()
