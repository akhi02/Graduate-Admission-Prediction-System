import streamlit as st
def app():
    st.success('This our home page')
	 
    if st.button("Abour Our Project"):
	 
        st.text('Prospective graduate students always face a dilemma in the process of deciding on universities of their choice while applying to masters programs.') 
        st.text(' While there are a good number of predictors and consultancies that guide a student, they arent always reliable since the decision is made based on past selected admissions.')
        st.text('A majority of students applying to masters programs face difficulty in shortlisting universities either because they are not aware of university rankings or would have been misinformed by seniors and fellow applicants.')
        st.text('This often results in students missing out on admissions and leads to complete wastage of resources.')
        st.text('To provide a solution to this problem we have come up with an idea that helps students to know about their admission status based on their scores and gives them a clear idea about the further steps in the admission process.')
        st.text('In this project, we present a Machine Learning based method where we use different algorithms to predict whether a particular student can get admission into his desired university or not.')