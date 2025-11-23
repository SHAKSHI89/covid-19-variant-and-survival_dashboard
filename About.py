import streamlit as st

st.markdown("<h1 style='text-align: center; color: black;'> About Dataset </h1>", unsafe_allow_html=True)

st.subheader("Overview :")
st.markdown("This dataset is an important resource to understand the global spread of the COVID-19 pandemic. It mainly focuses on how different SARS-CoV-2 variants and their mutations affected the length and speed of local outbreaks. During the pandemic, the virus changed into many variants, and each variant spread in a different way. Some were more infectious, while some lasted longer in certain areas. To study these changes, this dataset brings together two types of information: details about the variants and epidemiological data such as cases, infection rates, and the duration of outbreaks. By combining this information, researchers and data scientists can clearly see how mutations of the virus shaped the course of the pandemic. They can compare different regions, identify patterns, and understand why some outbreaks ended quickly while others continued for longer. The insights from this dataset are helpful for both researchers and health officials, as they can improve planning, prevention, and response strategies in the future. In simple words, this dataset gives a complete picture of how variants and mutations influenced the COVID-19 situation around the world.")
st.subheader("Key features")
st.markdown(" - Global Coverage :- Includes data from multiple countries.")
st.markdown(" - Variant-Specific Information :- Detailed records for various SARS-CoV-2 variants.")
st.markdown(" - Epidemic Duration :- Data on the duration of local epidemics, accounting for right-censoring.")
st.markdown(" - Epidemiological Variables :- Includes mortality rates, a proxy for R0, transmission proxies, and other pertinent variables.")
st.markdown(" - Geographical characteristics :- Include a continent variable for exploring geographical patterns.")
st.markdown(" - Time varying variables :-Include the number of waves and the number of variants in the different countries for more in-depth exploration.")