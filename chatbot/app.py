import streamlit as st
import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# ── Page config ───────────────────────────────────────────────────
st.set_page_config(
    page_title="Ecom AI Chatbot",
    page_icon="🛒",
    layout="centered"
)

# ── Cache heavy components ────────────────────────────────────────
@st.cache_resource
def load_chain():
    from chatbot.chain import ask
    return ask

st.title("🛒 Ecom AI Chatbot")
st.caption("Powered by Llama 3 + DuckDB + ChromaDB")

# Show loading state
with st.spinner("Loading AI model... please wait"):
    ask = load_chain()

st.success("Ready! Ask me anything about your ecommerce data.")

# ── Suggested questions ───────────────────────────────────────────
st.markdown("**Try asking:**")
col1, col2 = st.columns(2)
with col1:
    st.markdown("- Which category makes the most revenue?")
    st.markdown("- What is the average delivery time?")
with col2:
    st.markdown("- Which sellers have the best ratings?")
    st.markdown("- How many orders were canceled?")

st.divider()

# ── Chat history ──────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "sql" in message:
            with st.expander("View SQL"):
                st.code(message["sql"], language="sql")
        if "data" in message:
            with st.expander("View Data"):
                st.dataframe(message["data"])

# ── Chat input ────────────────────────────────────────────────────
if prompt := st.chat_input("Ask a question about your ecommerce data..."):

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            result = ask(prompt)

        if "error" in result:
            response = f"❌ Error: {result['error']}"
            st.markdown(response)
            st.session_state.messages.append({
                "role": "assistant",
                "content": response
            })
        else:
            st.markdown(result["answer"])
            with st.expander("View SQL"):
                st.code(result["sql"], language="sql")
            with st.expander("View Data"):
                st.dataframe(result["result"])

            st.session_state.messages.append({
                "role": "assistant",
                "content": result["answer"],
                "sql": result["sql"],
                "data": result["result"]
            })