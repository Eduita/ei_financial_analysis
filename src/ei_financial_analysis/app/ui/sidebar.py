
import streamlit as st
from core.config import SimulationConfig

def sidebar_inputs():
    initial_cash = st.sidebar.number_input("Initial Cash", 1000, 1_000_000, 100_000)
    years = st.sidebar.number_input("Years", 1, 20, 5)
    steps_per_year = st.sidebar.number_input("Steps per Year", 50, 252, 252)
    simulations = st.sidebar.number_input("Simulations", 100, 10000, 2000)
    mu = st.sidebar.number_input("SPY Drift (mu)", 0.0, 0.20, 0.08)
    sigma = st.sidebar.number_input("SPY Volatility (sigma)", 0.05, 0.60, 0.15)
    theta = st.sidebar.number_input("Mean Reversion (theta)", 0.0, 2.0, 0.78)
    bond_rate = st.sidebar.number_input("Bond Rate", 0.0, 0.10, 0.03)
    start_price = st.sidebar.number_input("SPY Start Price", 100, 10000, 6345)
    strategy = st.sidebar.selectbox("Strategy", ["Lump Sum", "DCA"])
    n_investments = st.sidebar.selectbox("DCA Tranches", [2, 5, 10, 20], index=2)
    weight_range = st.sidebar.slider("SPY Weight Range", 0.0, 1.0, (0.0, 1.0), 0.05)

    return SimulationConfig(
        initial_cash, years, steps_per_year, simulations,
        mu, sigma, theta, bond_rate, start_price,
        strategy, n_investments, weight_range
    )
