import os
import shutil
from datetime import datetime
from typing import Tuple
import PyPDF2

class FileManager:
    def __init__(self, base_path: str = "data/companies"):
        self.base_path = base_path
        os.makedirs(base_path, exist_ok=True)
        
        # Create uploads directory
        self.uploads_path = "data/uploads"
        os.makedirs(self.uploads_path, exist_ok=True)
    
    def extract_text_from_pdf(self, pdf_path: str) -> Tuple[str, int]:
        """
        Extract text from PDF
        Returns: (text_content, num_pages)
        """
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                num_pages = len(pdf_reader.pages)
                
                text = ""
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
                
                return text.strip(), num_pages
        except Exception as e:
            raise Exception(f"Failed to extract text from PDF: {str(e)}")
    
    def create_company_folder(self, company_name: str) -> str:
        """Create folder for company if it doesn't exist"""
        # Sanitize folder name
        folder_name = self._sanitize_folder_name(company_name)
        folder_path = os.path.join(self.base_path, folder_name)
        
        os.makedirs(folder_path, exist_ok=True)
        return folder_path
    
    def save_document(self, uploaded_file, company_name: str) -> Tuple[str, int]:
        """
        Save document to company folder
        Returns: (file_path, file_size)
        """
        # Create company folder
        folder_path = self.create_company_folder(company_name)
        
        # Generate unique filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        original_name = uploaded_file.name
        filename = f"{timestamp}_{original_name}"
        
        file_path = os.path.join(folder_path, filename)
        
        # Save file
        with open(file_path, 'wb') as f:
            f.write(uploaded_file.getbuffer())
        
        file_size = os.path.getsize(file_path)
        
        return file_path, file_size
    
    def _sanitize_folder_name(self, name: str) -> str:
        """Sanitize company name for use as folder name"""
        # Replace invalid characters
        invalid_chars = '<>:"/\\|?*'
        for char in invalid_chars:
            name = name.replace(char, '_')
        
        # Remove leading/trailing spaces and dots
        name = name.strip('. ')
        
        # Replace multiple spaces with single underscore
        name = '_'.join(name.split())
        
        return name
    
    def get_file_size_mb(self, size_bytes: int) -> float:
        """Convert bytes to MB"""
        return round(size_bytes / (1024 * 1024), 2)