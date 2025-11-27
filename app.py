import streamlit as st
import pandas as pd
from ai_agent import CompanyDetectionAgent
from database import DocumentDatabase
from file_manager import FileManager
import os

# Page configuration
st.set_page_config(
    page_title="PDF Company Sorter",
    page_icon="📄",
    layout="wide"
)

# Initialize components
@st.cache_resource
def init_components():
    agent = CompanyDetectionAgent()
    db = DocumentDatabase()
    fm = FileManager()
    return agent, db, fm

agent, db, fm = init_components()

# Title and description
st.title("📄 AI-Powered PDF Company Sorter")
st.markdown("Upload PDF documents and let AI automatically identify and organize them by company")

# Sidebar - Statistics
st.sidebar.header("📊 Statistics")
stats = db.get_statistics()
st.sidebar.metric("Total Companies", stats['total_companies'])
st.sidebar.metric("Total Documents", stats['total_documents'])
st.sidebar.metric("Avg AI Confidence", f"{stats['avg_confidence']}%")

# Main tabs
tab1, tab2, tab3 = st.tabs(["📤 Upload Document", "🏢 Companies", "📂 Browse Documents"])

# TAB 1: Upload Document
with tab1:
    st.header("Upload PDF Document")
    
    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=['pdf'],
        help="Upload a PDF document to automatically detect and sort by company"
    )
    
    if uploaded_file is not None:
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.info(f"📄 **File:** {uploaded_file.name}")
            st.info(f"📦 **Size:** {fm.get_file_size_mb(uploaded_file.size)} MB")
        
        with col2:
            if st.button("🚀 Process Document", type="primary", use_container_width=True):
                with st.spinner("Processing document..."):
                    try:
                        # Step 1: Save temporarily and extract text
                        temp_path = os.path.join("data/uploads", uploaded_file.name)
                        with open(temp_path, 'wb') as f:
                            f.write(uploaded_file.getbuffer())
                        
                        st.success("✅ Step 1: File uploaded")
                        
                        # Step 2: Extract text
                        text_content, num_pages = fm.extract_text_from_pdf(temp_path)
                        st.success(f"✅ Step 2: Extracted text from {num_pages} pages")
                        
                        # Step 3: AI Detection
                        with st.spinner("🤖 AI is analyzing the document..."):
                            result = agent.detect_company(text_content, uploaded_file.name)
                        
                        company_name = result['company_name']
                        confidence = result['confidence']
                        reasoning = result['reasoning']
                        
                        st.success(f"✅ Step 3: Company detected - **{company_name}** ({confidence:.0%} confidence)")
                        
                        # Step 4: Save to company folder
                        uploaded_file.seek(0)  # Reset file pointer
                        file_path, file_size = fm.save_document(uploaded_file, company_name)
                        st.success(f"✅ Step 4: Document saved to company folder")
                        
                        # Step 5: Update database
                        company_id = db.add_or_get_company(
                            company_name, 
                            fm.create_company_folder(company_name)
                        )
                        
                        db.add_document(
                            filename=uploaded_file.name,
                            company_name=company_name,
                            file_path=file_path,
                            file_size=file_size,
                            num_pages=num_pages,
                            confidence=confidence
                        )
                        st.success("✅ Step 5: Database updated")
                        
                        # Clean up temp file
                        os.remove(temp_path)
                        
                        # Display results
                        st.balloons()
                        st.success("### 🎉 Document Successfully Processed!")
                        
                        col_a, col_b = st.columns(2)
                        with col_a:
                            st.metric("Company", company_name)
                            st.metric("Confidence", f"{confidence:.0%}")
                        with col_b:
                            st.metric("Pages", num_pages)
                            st.metric("File Size", f"{fm.get_file_size_mb(file_size)} MB")
                        
                        with st.expander("🤔 AI Reasoning"):
                            st.write(reasoning)
                        
                        with st.expander("📄 Document Preview (first 500 chars)"):
                            st.text(text_content[:500] + "...")
                        
                    except Exception as e:
                        st.error(f"❌ Error processing document: {str(e)}")

# TAB 2: Companies Overview
with tab2:
    st.header("🏢 Companies Overview")
    
    companies = db.get_all_companies()
    
    if companies:
        df = pd.DataFrame(companies)
        df.columns = ['Company Name', 'Folder Path', 'Documents', 'Created At']
        
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Company Name": st.column_config.TextColumn("Company Name", width="large"),
                "Documents": st.column_config.NumberColumn("Documents", format="%d 📄"),
                "Created At": st.column_config.DatetimeColumn("Created At", format="YYYY-MM-DD HH:mm"),
            }
        )
        
        # Company selector for viewing documents
        st.subheader("📂 View Company Documents")
        selected_company = st.selectbox(
            "Select a company",
            options=[c['company_name'] for c in companies]
        )
        
        if selected_company:
            docs = db.get_company_documents(selected_company)
            if docs:
                st.write(f"**{len(docs)} documents** found for **{selected_company}**")
                
                docs_df = pd.DataFrame(docs)
                docs_df['file_size'] = docs_df['file_size'].apply(lambda x: f"{fm.get_file_size_mb(x)} MB")
                docs_df['confidence'] = docs_df['confidence'].apply(lambda x: f"{x:.0%}")
                
                st.dataframe(
                    docs_df,
                    use_container_width=True,
                    hide_index=True,
                    column_config={
                        "filename": "Filename",
                        "upload_date": st.column_config.DatetimeColumn("Upload Date", format="YYYY-MM-DD HH:mm"),
                        "file_size": "Size",
                        "num_pages": "Pages",
                        "confidence": "AI Confidence"
                    }
                )
            else:
                st.info("No documents found for this company")
    else:
        st.info("No companies yet. Upload your first document to get started!")

# TAB 3: Browse Documents
with tab3:
    st.header("📂 Browse All Documents")
    
    companies = db.get_all_companies()
    if companies:
        all_docs = []
        for company in companies:
            docs = db.get_company_documents(company['company_name'])
            all_docs.extend(docs)
        
        if all_docs:
            docs_df = pd.DataFrame(all_docs)
            docs_df['file_size'] = docs_df['file_size'].apply(lambda x: f"{fm.get_file_size_mb(x)} MB")
            docs_df['confidence'] = docs_df['confidence'].apply(lambda x: f"{x:.0%}")
            
            st.dataframe(
                docs_df,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "filename": "Filename",
                    "upload_date": st.column_config.DatetimeColumn("Upload Date", format="YYYY-MM-DD HH:mm"),
                    "file_size": "Size",
                    "num_pages": "Pages",
                    "confidence": "AI Confidence"
                }
            )
        else:
            st.info("No documents yet")
    else:
        st.info("No documents yet. Upload your first document to get started!")

# Footer
st.markdown("---")
st.markdown("Built with Streamlit 🎈 | AI-powered by Google Gemini 🤖")