import sqlite3
from datetime import datetime
from typing import List, Dict, Optional
import os

class DocumentDatabase:
    def __init__(self, db_path: str = "data/company_docs.db"):
        self.db_path = db_path
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.init_database()
    
    def init_database(self):
        """Initialize database tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Companies table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS companies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company_name TEXT UNIQUE NOT NULL,
                folder_path TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                document_count INTEGER DEFAULT 0
            )
        """)
        
        # Documents table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                company_id INTEGER NOT NULL,
                company_name TEXT NOT NULL,
                file_path TEXT NOT NULL,
                upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                file_size INTEGER,
                num_pages INTEGER,
                ai_confidence REAL,
                FOREIGN KEY (company_id) REFERENCES companies (id)
            )
        """)
        
        conn.commit()
        conn.close()
    
    def add_or_get_company(self, company_name: str, folder_path: str) -> int:
        """Add new company or get existing company ID"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Check if company exists
        cursor.execute("SELECT id FROM companies WHERE company_name = ?", (company_name,))
        result = cursor.fetchone()
        
        if result:
            company_id = result[0]
        else:
            # Insert new company
            cursor.execute("""
                INSERT INTO companies (company_name, folder_path, document_count)
                VALUES (?, ?, 0)
            """, (company_name, folder_path))
            company_id = cursor.lastrowid
        
        conn.commit()
        conn.close()
        return company_id
    
    def add_document(self, filename: str, company_name: str, file_path: str, 
                     file_size: int, num_pages: int, confidence: float):
        """Add document record"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get company ID
        cursor.execute("SELECT id FROM companies WHERE company_name = ?", (company_name,))
        company_id = cursor.fetchone()[0]
        
        # Insert document
        cursor.execute("""
            INSERT INTO documents 
            (filename, company_id, company_name, file_path, file_size, num_pages, ai_confidence)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (filename, company_id, company_name, file_path, file_size, num_pages, confidence))
        
        # Update company document count
        cursor.execute("""
            UPDATE companies 
            SET document_count = document_count + 1 
            WHERE id = ?
        """, (company_id,))
        
        conn.commit()
        conn.close()
    
    def get_all_companies(self) -> List[Dict]:
        """Get all companies with their stats"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT company_name, folder_path, document_count, created_at
            FROM companies
            ORDER BY document_count DESC
        """)
        
        companies = []
        for row in cursor.fetchall():
            companies.append({
                'company_name': row[0],
                'folder_path': row[1],
                'document_count': row[2],
                'created_at': row[3]
            })
        
        conn.close()
        return companies
    
    def get_company_documents(self, company_name: str) -> List[Dict]:
        """Get all documents for a company"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT filename, file_path, upload_date, file_size, num_pages, ai_confidence
            FROM documents
            WHERE company_name = ?
            ORDER BY upload_date DESC
        """, (company_name,))
        
        documents = []
        for row in cursor.fetchall():
            documents.append({
                'filename': row[0],
                'file_path': row[1],
                'upload_date': row[2],
                'file_size': row[3],
                'num_pages': row[4],
                'confidence': row[5]
            })
        
        conn.close()
        return documents
    
    def get_statistics(self) -> Dict:
        """Get overall statistics"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM companies")
        total_companies = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM documents")
        total_documents = cursor.fetchone()[0]
        
        cursor.execute("SELECT AVG(ai_confidence) FROM documents")
        avg_confidence = cursor.fetchone()[0] or 0
        
        conn.close()
        
        return {
            'total_companies': total_companies,
            'total_documents': total_documents,
            'avg_confidence': round(avg_confidence * 100, 2)
        }