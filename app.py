from pathlib import Path
import streamlit as st
from scrub import restore, scrub

st.set_page_config(page_title="Privacy Scrubber", layout="wide")
st.title("Privacy Scrubber")
names = st.text_input("Names to hide (comma separated)", "Jane Doe")
left, right = st.columns(2)
text = left.text_area("Your text", (Path(__file__).parent / "fixtures" / "sample.txt").read_text(), height=170)
clean, found = scrub(text, [n.strip() for n in names.split(",")])
right.markdown("Safe to send")
right.code(clean, language=None, wrap_lines=True)
st.subheader("What was hidden")
st.dataframe([{"placeholder": k, "original": v} for k, v in found.items()], hide_index=True)
reply = st.text_area("Paste the AI's reply to put the details back", "I will email [EMAIL_1] today.")
st.success(restore(reply, found))
