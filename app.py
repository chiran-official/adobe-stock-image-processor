import os
import streamlit as st
import google.generativeai as genai
from PIL import Image
import io

# Configure the app
st.set_page_config(
    page_title="Adobe Stock Image Processor",
    page_icon="🖼️",
    layout="wide"
)

# Define function to configure Gemini AI
def configure_genai(api_key):
    genai.configure(api_key=api_key)
    # Updated to use gemini-1.5-flash model instead of the deprecated gemini-pro-vision
    return genai.GenerativeModel('gemini-1.5-flash')

# Process image with Gemini AI
def process_image(model, image, num_keywords):
    prompt = f"""
    Analyze this image in detail. I need to submit it to Adobe Stock.
    
    Please provide THREE separate sections:
    
    1. TITLE: Create a concise, descriptive and marketable title (max 10 words).
    
    2. KEYWORDS: Generate exactly {num_keywords} relevant keywords separated by commas. 
       Focus on specific subjects, themes, compositions, styles, colors, and potential commercial uses.
       
    3. DESCRIPTION: Write a detailed description (50-100 words) that thoroughly explains what's in the image.
       Include visual details, context, mood, setting, and potential commercial applications.
    
    Format each section with clear headings "TITLE:", "KEYWORDS:", "DESCRIPTION:".
    """
    
    response = model.generate_content([prompt, image])
    return response.text

def main():
    st.title("Adobe Stock Image Processor")
    st.write("Upload images to generate titles, keywords, and descriptions optimized for Adobe Stock submissions")
    
    # API key input with secure handling
    api_key = st.text_input("Enter your Gemini AI API Key", type="password")
    st.info("Your API key is securely stored during this session only.")
    
    # Setting for number of keywords
    num_keywords = st.slider("Number of keywords to generate", min_value=5, max_value=50, value=25)
    
    # Image upload
    uploaded_files = st.file_uploader("Upload your images", type=["jpg", "jpeg", "png"], accept_multiple_files=True)
    
    if api_key and uploaded_files:
        try:
            # Configure Gemini AI
            model = configure_genai(api_key)
            
            for uploaded_file in uploaded_files:
                st.subheader(f"Processing: {uploaded_file.name}")
                
                # Display the image
                image = Image.open(uploaded_file)
                st.image(image, caption=uploaded_file.name, use_column_width=True)
                
                # Process button for each image
                if st.button(f"Process {uploaded_file.name}", key=uploaded_file.name):
                    with st.spinner("Analyzing image with Gemini AI..."):
                        result = process_image(model, image, num_keywords)
                        
                    # Display results
                    st.markdown("### Results")
                    st.markdown(result)
                    
                    # Add a download button for the results
                    st.download_button(
                        label="Download Results as Text",
                        data=result,
                        file_name=f"{os.path.splitext(uploaded_file.name)[0]}_stock_details.txt",
                        mime="text/plain"
                    )
                
                st.divider()
                
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
            st.info("Please check your API key and try again.")
    
    # Instructions
    with st.expander("How to use this app"):
        st.markdown("""
        1. Get a Gemini AI API key from [Google AI Studio](https://makersuite.google.com/)
        2. Enter your API key in the field above
        3. Set the desired number of keywords to generate
        4. Upload your image(s)
        5. Click "Process" for each image
        6. Download the results for use with Adobe Stock
        
        The app will analyze each image and generate:
        - A marketable title
        - Your specified number of relevant keywords
        - A detailed description optimized for Adobe Stock
        """)
    
    # Footer
    st.markdown("---")
    st.caption("Image Description Generator for Adobe Stock | Create by Chiran.S")

if __name__ == "__main__":
    main()