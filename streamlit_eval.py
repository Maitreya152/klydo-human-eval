import streamlit as st
import json
import random
import os

DATA_FILE = "detailed_search_results_final.json"
OUTPUT_FILE = "human_eval_results_final.jsonl"

st.set_page_config(layout="wide")

@st.cache_data
def load_data():
    with open(DATA_FILE, "r") as f:
        return json.load(f)

QUERIES_LIST_FILE = "iaa_queries_50.txt"

def load_queries():
    if os.path.exists(QUERIES_LIST_FILE):
        with open(QUERIES_LIST_FILE, "r") as f:
            return [line.strip() for line in f if line.strip()]
    return []

data = load_data()
all_available_queries = load_queries()
# Only keep queries that exist in our data file
queries = [q for q in all_available_queries if q in data]

def get_starting_index():
    if os.path.exists(OUTPUT_FILE):
        with open(OUTPUT_FILE, "r") as f:
            return len([line for line in f if line.strip()])
    return 0

if "current_index" not in st.session_state:
    st.session_state.current_index = get_starting_index()

if "mapping" not in st.session_state:
    st.session_state.mapping = {}

if st.session_state.current_index >= len(queries):
    st.success("All queries evaluated! Thank you.")
    st.stop()

query = queries[st.session_state.current_index]

# Ensure we have a mapping for this query
if query not in st.session_state.mapping:
    options = ["clip", "prod_hybrid"]
    random.shuffle(options)
    st.session_state.mapping[query] = {"A": options[0], "B": options[1]}

current_mapping = st.session_state.mapping[query]
method_a = current_mapping["A"]
method_b = current_mapping["B"]

def save_result(choice):
    result = {
        "query": query,
        "method_A_type": method_a,
        "method_B_type": method_b,
        "human_choice": choice,
        "winning_method": method_a if choice == "A" else (method_b if choice == "B" else "Tie")
    }
    
    with open(OUTPUT_FILE, "a") as f:
        f.write(json.dumps(result) + "\n")
        
    st.session_state.current_index += 1

st.title("Human Evaluation UI - Search Results")
st.subheader(f"Query {st.session_state.current_index + 1} / {len(queries)}: `{query}`")

st.markdown("---")

results_a = data[query].get(method_a, [])[:5]
results_b = data[query].get(method_b, [])[:5]

col1, col2 = st.columns(2)

def render_results(results):
    if not results:
        st.write("No results found.")
        return
        
    for i in range(0, len(results), 2):
        cols = st.columns(2)
        target = results[i]
        with cols[0]:
            st.image(target["image_url"], caption=f"{target.get('brand')} | {target.get('price')}", use_container_width=True)
            
        if i + 1 < len(results):
            target_2 = results[i+1]
            with cols[1]:
                st.image(target_2["image_url"], caption=f"{target_2.get('brand')} | {target_2.get('price')}", use_container_width=True)

with col1:
    st.header("Method A")
    render_results(results_a)

with col2:
    st.header("Method B")
    render_results(results_b)

st.markdown("---")
st.markdown("### Which method produced better results?")

b_col1, b_col2, b_col3, _ = st.columns([1, 1, 1, 3])

with b_col1:
    if st.button("🏆 Method A is Better", use_container_width=True):
        save_result("A")
        st.rerun()

with b_col2:
    if st.button("🤝 Tie / Not Sure", use_container_width=True):
        save_result("Tie")
        st.rerun()

with b_col3:
    if st.button("🏆 Method B is Better", use_container_width=True):
        save_result("B")
        st.rerun()
