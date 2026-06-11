import streamlit as st
import arr_pax_reader_v2 as my_script
#from io import BytesIO
import io
import openpyxl

st.title("✈️➡️🖥️")
st.title("PAX Reader for Arriving Passengers")
st.write(" ")
st.write("Upload an HTML file to begin transfer into SkyCore.")

uploaded_file = st.file_uploader(
    "Choose an HTML file",
    type=["html"],
    help="Only .html files provided by Immigration Services of Costa Rica are accepted."
)

if uploaded_file:
    st.success("File successfully uploaded!")

    # Button to launch conversation
    if st.button("Transfer data to SkyCore"):
        with st.spinner("Transfer in progress..."):
            try:
                
                # Read uploaded file
                content_bytes = uploaded_file.read()

                # Convert the file in str for decoding
                html_str = content_bytes.decode("latin-1")

                #Decode the file with my_script
                df,name_xlsx = my_script.transfer(html_str)

                # Export xlsx
                output = io.BytesIO()
                df.to_excel(output, index=False, engine="openpyxl")
                output.seek(0)

                st.success("Transfer Succesfully Executed !")
                st.download_button(
                    label="⬇️ Download XLSX file",
                    data=output,
                    file_name=name_xlsx,
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
            except Exception as e:
                st.error(f"Error during transfer : {e}")