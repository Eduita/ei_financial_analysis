
import streamlit as st
from core.simulator import run_simulation
from ui.sidebar import sidebar_inputs
from ui.display import show_results

st.set_page_config(layout="wide")
st.title("SPY + Bond Portfolio Strategy Simulator")

# Sidebar configuration
config = sidebar_inputs()

# Run simulation
results = run_simulation(config)

# Display results
show_results(results)
